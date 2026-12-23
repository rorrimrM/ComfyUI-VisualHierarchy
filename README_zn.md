# ComfyUI-VisualHierarchy

```
[English](README.md) | 简体中文
```

**面向 AI 生成图像的视觉层级控制插件。**

VisualHierarchy 是一个 ComfyUI 自定义节点插件，旨在改善 AI 生成图像中背景细节过多、局部对比度过高、主体与背景视觉层级不明确等问题。

通过自动语义分割或手动绘制蒙版，用户可以在图像放大重绘过程中控制不同区域的细节、对比度及重绘权重，从而实现更加符合创作意图的视觉表达。

## 效果展示

### 动漫角色插画

| 原始图像                                             | 常规放大重绘                                        | VisualHierarchy                                        | 权重图                                                 |
| ---------------------------------------------------- | --------------------------------------------------- | ------------------------------------------------------ | ------------------------------------------------------ |
| ![原图](README.assets/ComfyUI_temp_inmpu_00005_.png) | ![一般放大](./assets/ComfyUI_temp_hvxib_00001_.png) | ![效果图](README.assets/ComfyUI_temp_cmiep_00001_.png) | ![热值图](README.assets/ComfyUI_temp_sfoja_00001_.png) |

### 写实风格概念场景

| 原始图像                      | 常规放大重绘                                             | VisualHierarchy                                        | 权重图                                              |
| ----------------------------- | -------------------------------------------------------- | ------------------------------------------------------ | --------------------------------------------------- |
| ![原图](./assets/scenery.jpg) | ![一般放大](README.assets/ComfyUI_temp_yztrp_00001_.png) | ![效果图](README.assets/ComfyUI_temp_qppec_00003_.png) | ![本地截图](./assets/ComfyUI_temp_sfoja_00004_.png) |

## 核心功能

- **自动语义分割**：结合 Florence2 与 SAM2 自动识别图像主体。
- **手动蒙版控制**：自由指定需要加强或减弱的图像区域。
- **连续重要程度地图**：支持多层级视觉权重，而非简单的主体与背景二元分类。
- **分区放大重绘**：结合 Differential Diffusion，实现不同区域的差异化重绘。
- **多尺度细节控制**：独立调整不同空间频率的图像细节。
- **区域对比度调整**：降低非重点区域的视觉干扰。
- **自适应边缘保护**：在调整细节的同时减少重要结构的损失。

## 主要节点

| 节点                    | 功能                               |
| ----------------------- | ---------------------------------- |
| VH Mask Processor V2    | 蒙版合并、扩张、收缩与羽化         |
| VH Importance Map       | 生成连续的重要程度地图             |
| VH Importance Refine V2 | 手动修正指定区域的重要程度         |
| VH Denoise Map          | 生成分区重绘的采样权重             |
| VH Visual Hierarchy V2  | 统一调整区域细节、对比度与边缘保护 |
| VH Map Preview          | 预览不同类型的控制地图             |
| VH Hierarchy Metrics    | 图像处理效果的量化评估             |

## 安装

进入 ComfyUI 的 `custom_nodes` 目录：

```
cd ComfyUI/custom_nodes
```

克隆本仓库：

```
git clone https://github.com/rorrimrM/ComfyUI-VisualHierarchy.git
```

重启 ComfyUI，在节点菜单中搜索 `VisualHierarchy` 即可使用。

核心节点直接使用 ComfyUI 已有的 PyTorch 环境，无需额外安装第三方 Python 库。

如需使用自动语义分割功能，请安装以下插件：

- [ComfyUI-Florence2](https://github.com/kijai/ComfyUI-Florence2)
- [ComfyUI-segment-anything-2](https://github.com/kijai/ComfyUI-segment-anything-2)

示例工作流位于 [workflows](./workflows/) 目录中。

## 开源许可证

本项目的许可条款见 [LICENSE](LICENSE)。

外部插件及模型遵循各自的许可证。
