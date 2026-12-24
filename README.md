# Blender Exploded Macro

上传产品细节图，让助手根据外形、材质和装配关系制作 Blender 拆解短片。提供透明工业和银灰棚拍两种风格。

**Blender 4.5 LTS · Cycles · 24 fps**

## Transparent Industrial CGI

![透明工程塑料、精密金属和分层装配的八个关键帧](references/transparent.jpg)

透过工程塑料看清内部结构，借金属倒角和反射表现加工精度。零件在空中逐层装配，微距镜头呈现机械联动。适合相机镜头、无人机、机械手表和耳机等产品。

**只需提供产品细节图。** 在支持此技能和本地 Blender 的助手中选择 `$blender-exploded-macro`，上传图片即可。需要指定交付方式时可以这样写。

> 用 $blender-exploded-macro 按我上传的产品细节图做一条透明工业 CGI 拆解动画。保留外形和配色，先给我看关键帧。

助手解读图片，整理零件、材质和运动关系，再调用 Blender。单张外观图无法确定的内部结构会按示意处理。已有模型或尺寸也可一并提供。

[制作指南](references/transparent-industrial.md) · [查看透明工业模板](assets/transparent/) · [技能说明](SKILL.md)

## 银灰棚拍与多角度悬停

整机悬停后沿装配方向分开零件，用五个近景交代结构，最后在镜头回拉时完成组装。默认 2560 × 1440，8 秒。

为了让模型在不同角度都对得上实物，可以把同款产品的多张照片一起上传。助手会先看现有资料，再提示你补充对当前镜头最有帮助的视角。

- **外观**可提供正面、背面、左右侧面和斜视图，必要时加俯视、底视图。
- **内部结构**可提供已有的内部照片、剖面图、爆炸图或 CAD 模型，尤其是零件与安装位的连接特写。
- **尺寸**可提供一个已知尺寸，例如壳体宽度、外径或孔距，帮助校准比例。

只有一张图也能先做外形预览。未能确认的内部结构会注明。补图后会用同一模型核对多个角度，再调整拆装路径和微距焦点。[查看补图与建模核对方法](references/modeling.md#多视图与内部结构核对)

![贴标机与机械腕表同步展开，从五处微距特写回到整机](references/preview.webp)

[播放同步样片](references/timing.mp4) · [查看 16 张关键帧](references/frames.jpg) · [阅读技能说明](SKILL.md)

## 快速开始

将仓库放到本地技能目录。需要 Blender 4.5 LTS、Python 3 和带 libx264 的 FFmpeg。以下命令适用于 macOS 和 Linux。

```bash
git clone https://github.com/zerakii12/blender-exploded-macro.git "${CODEX_HOME:-$HOME/.codex}/skills/blender-exploded-macro"
```

使用透明工业模板时，默认输出方形 1440 × 1440。要求 4K 时指定 3840 × 3840。导出 10 位 HEVC 需要带 libx265 的 FFmpeg。

### 试渲透明工业模板

在技能根目录运行以下命令可以预览透明装配动作。把 `switch` 换成 `speaker` 可试另一组动作。每次试渲使用新的输出目录。

```bash
blender -b --factory-startup --python-exit-code 1 -P assets/transparent/build.py -- switch preview transparent01
python3 scripts/export.py transparent01 transparent01/picks.jpg --board-only
```

### 试渲银灰棚拍模板

也可以在对话里指定原有的五机位运镜。

> 用 $blender-exploded-macro 做一条机械腕表多角度悬停拆解广告。先查看我上传的图片，告诉我补充哪些角度或机芯图能让模型更准确。抽出表冠后，依次展开表镜、表盘和机芯。侧拍齿轮，翻到背透，最后拉回完整腕表。先给我看八张关键帧，确认后再渲染。

首次试做可以用这个仓库里的光圈模组。在仓库根目录执行以下命令。把 `product` 换成 `A` 或 `B` 即可查看另外两套示例。

```bash
blender -b --factory-startup --python-exit-code 1 -P assets/starter/build.py -- product preview review01
python3 scripts/export.py review01 review01/picks.jpg --board-only
```

打开 `review01/picks.jpg` 检查构图。制作新产品时，需在工作副本中替换几何、装配关系、焦点和灯位。[完整渲染和导出流程](references/workflow.md)包含 CPU 与 GPU 选项、独立工程和逐帧检查命令。

## 银灰棚拍的五处微距

| 阶段 | 贴标机 | 机械腕表 |
| --- | --- | --- |
| 先看外形 | 握把与出料口 | 表盘正面 |
| 1 · 外部识别件 | 前盖和铰轴 | 下沉小秒盘 |
| 2 · 内部机构 | 送纸轮 | 摆轮与游丝 |
| 3 · 侧面微距 | 卷轴辐条 | 轮齿与发条盒 |
| 4 · 反向观察 | 屏框俯视 | 底盖与背透 |
| 5 · 独立小件 | 电池和底座 | 表冠和螺纹轴 |
| 回拉 | 前盖装合 | 完整腕表 |

- [建模和材质](references/modeling.md)介绍连接件、倒角、拉丝方向、抛光面与黑色外壳的轮廓光。
- [镜头节奏表](references/motion.md)列出每次推进和停看的帧段，附遮挡和焦点排查方法。
- [运动函数](assets/starter/motion.py)分别控制零件轨迹、取景中心和对焦点。
- [场景检查](scripts/check_scene.py)检查尺寸、帧率、机位方向和首尾归位。检查完仍需观看成片。

## English

Attach product detail images and invoke `$blender-exploded-macro`. The assistant identifies components and prepares a local scene description. Unseen internals are treated as illustrative. [Transparent Industrial CGI](references/transparent-industrial.md) combines refractive housings, machined metal, floating assemblies and macro motion in square renders up to 3840 × 3840. The [original studio workflow](references/workflow.md) uses five macro views and returns to the assembled product in a 16:9 frame. Both workflows support editable Blender scenes, preview frames and silent video.
