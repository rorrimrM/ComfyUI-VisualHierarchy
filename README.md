# ComfyUI-VisualHierarchy

```
English | [简体中文](README_zn.md)
```

**A visual hierarchy control plugin for AI-generated images.**

VisualHierarchy is a ComfyUI custom node extension designed to address common issues in AI-generated images, such as excessive background detail, overly strong local contrast, and an unclear visual hierarchy between the main subject and the background.

Through automatic semantic segmentation or manually drawn masks, users can control the detail, contrast, and refinement weights of different image regions during upscaling and diffusion refinement, achieving results that better reflect their artistic intent.

## Visual Examples

### Anime Character Illustration

| Original Image | Conventional Upscaling and Refinement | VisualHierarchy | Weight Map |
| :---: | :---: | :---: | :---: |
| ![Original Image](README.assets/ComfyUI_temp_inmpu_00005_.png) | ![Conventional Upscaling](./assets/ComfyUI_temp_hvxib_00001_.png) | ![VisualHierarchy Result](README.assets/ComfyUI_temp_cmiep_00001_.png) | ![Weight Heatmap](README.assets/ComfyUI_temp_sfoja_00001_.png) |

### Realistic Environment Concept Art

| Original Image | Conventional Upscaling and Refinement | VisualHierarchy | Weight Map |
| :---: | :---: | :---: | :---: |
| ![Original Image](./assets/scenery.jpg) | ![Conventional Upscaling](README.assets/ComfyUI_temp_yztrp_00001_.png) | ![VisualHierarchy Result](README.assets/ComfyUI_temp_qppec_00003_.png) | ![Weight Map](./assets/ComfyUI_temp_sfoja_00004_.png) |

## Core Features

- **Automatic Semantic Segmentation:** Combines Florence2 and SAM2 to automatically identify image subjects.
- **Manual Mask Control:** Freely specify regions to enhance or suppress.
- **Continuous Importance Mapping:** Supports multiple levels of visual importance rather than a simple binary subject-background classification.
- **Regional Upscaling and Refinement:** Integrates with Differential Diffusion to refine different image regions selectively.
- **Multi-Scale Detail Control:** Adjusts image details at different spatial frequencies independently.
- **Regional Contrast Adjustment:** Reduces visual distractions in areas of lower importance.
- **Adaptive Edge Protection:** Helps preserve important image structures while adjusting detail.

## Main Nodes

| Node | Function |
| --- | --- |
| VH Mask Processor V2 | Mask merging, expansion, erosion, and feathering |
| VH Importance Map | Generates a continuous visual importance map |
| VH Importance Refine V2 | Manually adjusts the importance of selected regions |
| VH Denoise Map | Generates sampling weights for regional diffusion refinement |
| VH Visual Hierarchy V2 | Unified regional detail, contrast, and edge protection control |
| VH Map Preview | Visualizes different types of control maps |
| VH Hierarchy Metrics | Quantitative evaluation of image-processing results |

## Installation

Navigate to the ComfyUI `custom_nodes` directory:

```bash
cd ComfyUI/custom_nodes
```

Clone this repository:

```bash
git clone https://github.com/rorrimrM/ComfyUI-VisualHierarchy.git
```

Restart ComfyUI and search for `VisualHierarchy` in the node menu.

The core nodes use ComfyUI's existing PyTorch environment and do not require additional third-party Python libraries.

To use automatic semantic segmentation, install the following custom node extensions:

- [ComfyUI-Florence2](https://github.com/kijai/ComfyUI-Florence2)
- [ComfyUI-segment-anything-2](https://github.com/kijai/ComfyUI-segment-anything-2)

Example workflows are available in the [workflows](./workflows/) directory.

## License

See the [LICENSE](LICENSE) file for the licensing terms of this project.

External extensions and models are subject to their respective licenses.
