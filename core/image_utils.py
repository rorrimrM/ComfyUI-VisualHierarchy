"""Tensor validation and spatial operations. IMAGE = BHWC; MASK = BHW."""
import math
import torch
import torch.nn.functional as F


def _unit(t, name):
    if not isinstance(t, torch.Tensor):
        raise TypeError(f"{name} must be a torch.Tensor")
    t = t.float()
    if not t.numel() or not torch.isfinite(t).all():
        raise ValueError(f"{name} is empty or contains NaN/Inf")
    return t.clamp(0, 1)


def validate_image(image):
    if not isinstance(image, torch.Tensor) or image.ndim != 4 or image.shape[-1] != 3:
        raise ValueError("IMAGE must have shape [B,H,W,3]")
    return _unit(image, "IMAGE")


def normalize_mask(mask):
    if not isinstance(mask, torch.Tensor):
        raise TypeError("MASK must be a torch.Tensor")
    if mask.ndim == 2:
        mask = mask.unsqueeze(0)
    elif mask.ndim == 4 and mask.shape[-1] == 1:
        mask = mask[..., 0]
    if mask.ndim != 3:
        raise ValueError("MASK must have shape [H,W], [B,H,W], or [B,H,W,1]")
    return _unit(mask, "MASK")


def resize_mask(mask, height, width):
    m = normalize_mask(mask)
    if min(height, width) < 1:
        raise ValueError("Invalid target size")
    if m.shape[-2:] == (height, width):
        return m
    return F.interpolate(m[:, None], size=(height, width), mode="bilinear", align_corners=False)[:, 0].clamp(0, 1)


def match_mask(mask, batch, height, width, device=None):
    m = resize_mask(mask, height, width)
    if device is not None:
        m = m.to(device)
    if m.shape[0] == 1 and batch > 1:
        m = m.expand(batch, -1, -1)
    if m.shape[0] != batch:
        raise ValueError(f"MASK batch {m.shape[0]} does not match IMAGE batch {batch}. Use VH Mask Processor V2 to merge instances.")
    return m


def prepare_mask(mask, image):
    image = validate_image(image)
    return match_mask(mask, *image.shape[:3], image.device)[..., None]


def scale_for(t, adaptive=True):
    # BHW only
    return min(t.shape[-2:]) / 1024.0 if adaptive else 1.0


def pixels(value, scale):
    return int(math.floor(abs(float(value)) * scale + .5))


def gaussian(t, sigma):
    """Separable Gaussian for BHW; replicate borders; sigma in pixels."""
    if sigma <= .05:
        return t
    radius = max(1, int(math.ceil(3 * sigma)))
    axis = torch.arange(-radius, radius + 1, device=t.device, dtype=t.dtype)
    k = torch.exp(-.5 * (axis / sigma).square())
    k = k / k.sum()
    x = t[:, None]
    x = F.conv2d(F.pad(x, (radius, radius, 0, 0), mode="replicate"), k.view(1, 1, 1, -1))
    x = F.conv2d(F.pad(x, (0, 0, radius, radius), mode="replicate"), k.view(1, 1, -1, 1))
    return x[:, 0]


def morph(mask, radius, dilate=True):
    """Separable square max/min filter; signed radius handled by callers."""
    radius = int(radius)
    if radius <= 0:
        return mask
    x = mask[:, None] if dilate else -mask[:, None]
    k = radius * 2 + 1
    x = F.max_pool2d(x, (1, k), stride=1, padding=(0, radius))
    x = F.max_pool2d(x, (k, 1), stride=1, padding=(radius, 0))
    return x[:, 0] if dilate else -x[:, 0]


def adjust_mask(mask, expand=0, feather=0, adaptive=True, opening=0, closing=0):
    m = normalize_mask(mask)
    s = scale_for(m, adaptive)
    if pixels(opening, s):
        r = pixels(opening, s)
        m = morph(morph(m, r, False), r, True)
    if pixels(closing, s):
        r = pixels(closing, s)
        m = morph(morph(m, r, True), r, False)
    m = morph(m, pixels(expand, s), expand >= 0)
    return gaussian(m, float(feather) * s).clamp(0, 1)


def srgb_to_linear(x):
    return torch.where(x <= .04045, x / 12.92, ((x + .055) / 1.055).pow(2.4))


def linear_to_srgb(x):
    x = x.clamp(0, 1)
    return torch.where(x <= .0031308, 12.92*x, 1.055*x.pow(1/2.4)-.055).clamp(0, 1)


def luminance(rgb):
    return (rgb * rgb.new_tensor([.2126, .7152, .0722])).sum(dim=-1)


def replace_luminance(rgb, y, target):
    """Preserve linear RGB ratios where possible; gamut-limit highlights."""
    target = target.clamp(0, 1)
    gain = target / y.clamp_min(1e-8)
    gain = torch.minimum(gain, 1 / rgb.amax(dim=-1).clamp_min(1e-8))
    out = rgb * gain[..., None]
    return torch.where((y > 1e-8)[..., None], out, target[..., None].expand_as(rgb))


def gradient(y):
    k = y.new_tensor([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]) / 8
    x = F.pad(y[:, None], (1, 1, 1, 1), mode="replicate")
    gx = F.conv2d(x, k.view(1, 1, 3, 3))[:, 0]
    gy = F.conv2d(x, k.T.contiguous().view(1, 1, 3, 3))[:, 0]
    return torch.sqrt(gx.square() + gy.square())
