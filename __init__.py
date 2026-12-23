"""VisualHierarchy — regional control of detail, contrast and diffusion masks."""
from .nodes import main_nodes, advanced_nodes, legacy_nodes

__version__ = "1.0.0-rc.1"

_CORE = {
    "VHMaskProcessorV2": "VH Mask Processor V2",
    "VHImportanceMap": "VH Importance Map",
    "VHImportanceRefineV2": "VH Importance Refine V2",
    "VHDenoiseMap": "VH Denoise Map",
    "VHVisualHierarchyV2": "VH Visual Hierarchy V2",
    "VHMapPreview": "VH Map Preview",
    "VHHierarchyMetrics": "VH Hierarchy Metrics",
}
_ADVANCED = {
    "VHRegionalDetail": "VH Regional Detail",
    "VHRegionalContrast": "VH Regional Contrast",
    "VHEdgeMap": "VH Edge Map",
    "VHFrequencyPreview": "VH Frequency Preview",
    "VHLatentInspector": "VH Latent Inspector",
    "VHImportanceResizeToImage": "VH Importance Resize To Image",
    "VHImportanceResizeToLatent": "VH Importance Resize To Latent",
}
_LEGACY = {
    "VHInvertImage":"VH Invert Image", "VHBasicContrast":"VH Basic Contrast",
    "VHMaskFeather":"VH Mask Feather", "VHSegmentationMaskAdapter":"VH Segmentation Mask Adapter",
    "VHMaskOverlay":"VH Mask Overlay", "VHImportanceMerge":"VH Importance Merge",
    "VHImportancePreview":"VH Importance Preview", "VHMaskProcessor":"VH Mask Processor",
    "VHImportanceRefine":"VH Importance Refine", "VHImportanceSwitch":"VH Importance Switch",
    "VHVisualHierarchy":"VH Visual Hierarchy", "VHDenoisePreview":"VH Denoise Preview",
}

NODE_CLASS_MAPPINGS = {
    **{k:getattr(main_nodes,k) for k in _CORE},
    **{k:getattr(advanced_nodes,k) for k in _ADVANCED},
    **{k:getattr(legacy_nodes,k) for k in _LEGACY},
}
NODE_DISPLAY_NAME_MAPPINGS = {
    **_CORE, **_ADVANCED, **{k:v+" [Legacy]" for k,v in _LEGACY.items()},
}
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
