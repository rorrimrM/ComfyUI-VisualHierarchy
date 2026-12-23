"""Diagnostic measurements. Metrics do not establish aesthetic quality."""
import csv
import math
from pathlib import Path
import threading
import torch
from .image_utils import validate_image, prepare_mask, srgb_to_linear, luminance, morph, gaussian, scale_for, pixels, gradient
from .hierarchy import decomposition

_LOCK = threading.Lock()


def _avg(x, mask):
    n = mask.sum().item()
    return (x*mask).sum().item()/n if n > 0 else None


def _ratio(a,b):
    return a/b if a is not None and b is not None and b > 1e-12 else None


def hierarchy_metrics(reference, result, subject_mask, boundary_radius=6, contrast_sigma=8, edge_threshold=.03, adaptive=True):
    a,b = validate_image(reference),validate_image(result)
    if a.shape != b.shape:
        raise ValueError("Reference and result must have identical B,H,W,3")
    b = b.to(a.device)
    m = (prepare_mask(subject_mask,a)[...,0] > .5).float()
    r = pixels(boundary_radius,scale_for(m,adaptive))
    core = morph(m,r,False)
    outer = morph(m,r,True)
    regions = {"subject":core,"background":1-outer,"boundary":outer-core}
    ya,yb = luminance(srgb_to_linear(a)),luminance(srgb_to_linear(b))
    _,ba = decomposition(ya,adaptive); _,bb = decomposition(yb,adaptive)
    s = scale_for(m,adaptive)
    la = ya-gaussian(ya,contrast_sigma*s); lb = yb-gaussian(yb,contrast_sigma*s)
    ga,gb = gradient(ya)*max(s,.125), gradient(yb)*max(s,.125)
    out = {}
    for name,region in regions.items():
        out[name+"_pixels"] = int(region.sum().item())
        out[name+"_mae"] = _avg((ya-yb).abs(),region)
        for band,x,y in zip(("fine","medium","coarse"),ba,bb):
            ref, res = _avg(x.square(),region),_avg(y.square(),region)
            out[f"{name}_{band}_ref_energy"] = ref
            out[f"{name}_{band}_result_energy"] = res
            out[f"{name}_{band}_retention"] = _ratio(res,ref)
        av,bv = _avg(la.square(),region),_avg(lb.square(),region)
        out[name+"_local_rms_ref"] = math.sqrt(av) if av is not None else None
        out[name+"_local_rms_result"] = math.sqrt(bv) if bv is not None else None
        edges = region*(ga>=edge_threshold)
        out[name+"_edge_retention"] = _ratio(_avg(gb,edges),_avg(ga,edges))
    out["boundary_gradient_mae"] = _avg((gb-ga).abs(),regions["boundary"])
    return out


def write_csv(row, path):
    path = Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    with _LOCK:
        exists = path.exists() and path.stat().st_size > 0
        if exists:
            with path.open(encoding="utf-8",newline="") as f:
                if next(csv.reader(f),None) != list(row):
                    raise ValueError("Metrics CSV header differs; rename the old CSV before continuing.")
        with path.open("a",encoding="utf-8",newline="") as f:
            w = csv.DictWriter(f,fieldnames=list(row))
            if not exists: w.writeheader()
            w.writerow(row)
