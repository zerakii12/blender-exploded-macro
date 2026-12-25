# 产品制作与扩展

## 从用户意图到 Blender

使用 Blender 4.5 LTS、Cycles 和 Python 3。以下命令在技能根目录执行，输出到外部工作目录且每次用新名字。只用可信脚本。案例文件 `focus.json` 是演示用镜头模组。生产时根据本次产品建立自己的 [JSON 描述](transparent-industrial.md#新产品描述)，或在工作副本中导入真实网格。

| 交付 | 入口 | 会生成什么 |
| --- | --- | --- |
| 现有模型换材质 | `finish.py` | 指定槽改材质的新 .blend，保留原动画 |
| 新建完整模型 | `product model` | 无新增动画的 .blend |
| 单张效果图 | `product still` | 固定机位的 still.png 与 .blend |
| 用户审片 | `product preview` | 四张 PNG 和 shot.json |
| 动画工程 | `product scene` | 可逐帧检查的 .blend |
| 确认后制作全片 | `product render` | .blend 与连续 16 位 PNG，使用导出脚本生成 MP4 |

```bash
WORK="$PWD/../product-work"
BUILD="assets/transparent/build.py"
SPEC="assets/transparent/focus.json"
mkdir -p "$WORK"
```

## 已有工程只换材质

先在禁用自动执行的 Blender 副本里检查物体名、材质槽、网格厚度、共享数据和实际可见面。根据用户意图在工作目录生成 `slots.json`。以下名字仅为示例。单槽物体可直接映射，多槽物体只列出要替换的从 0 起算的槽位。映射之外的物体、镜片、标识和材质保持原样。

```json
{
  "Outer case": "housing",
  "Decorative ring": {"0": "steel", "2": "bright"},
  "Contacts": "copper"
}
```

```bash
blender -b --factory-startup --disable-autoexec "$WORK/input.blend" --python-exit-code 1 -P assets/transparent/finish.py -- --map "$WORK/slots.json" --look transparent --out "$WORK/styled.blend"
```

`housing` 与 `trim` 跟随所选风格。固定表面可用 `clear`、`satin_pc`、`alloy`、`steel`、`bright`、`graphite`、`copper`、`black` 和 `rubber`。只替换明确指定的可编辑网格槽。遇到共享网格时优先使用对象级材质。不要对已有工程运行会重置场景的 `build.py`。

检查前后同一时间点的相机、焦距、装配矩阵、未指定材质及资源路径。此入口保留灯光和几何。单面薄片缺少真实壁厚、场景缺少反射光源时，告知限制。用户允许改造时再在副本中补壁厚、倒角或反射板。不要把换材质当作自动重建内部机构。

## 新产品与独立静帧

```bash
blender -b --factory-startup --python-exit-code 1 -P "$BUILD" -- product model "$WORK/model01" --spec "$SPEC" --look transparent
blender -b --factory-startup --python-exit-code 1 -P "$BUILD" -- product still "$WORK/cover01" --spec "$SPEC" --look transparent --aspect 3:4 --width 1080 --samples 32
```

只需一组网格也能成立。以下是用于测试的单件透明筒，用户的产品要按实际外形重建。

```json
{
  "name": "Sleeve",
  "span_mm": 30,
  "parts": [{"shape":"ring", "radius":15, "inner":13, "height":8, "bevel":0.44, "mat":"housing"}]
}
```

## 运动与审片

按用户选择设置变量。`--look`、`--action`、`--camera` 分别覆盖产品描述中的同名字段。技术模板在没有显式动作时保持完整。即便描述中记录了分离距离，也不会据此自动拆开。助手在用户没有指定风格时先按 [SKILL.md](../SKILL.md) 让用户看图选择。

```bash
LOOK=transparent
ACTION=intact
CAMERA=orbit
ASPECT=1:1
SECONDS_OUT=8
WIDTH=1440
blender -b --factory-startup --python-exit-code 1 -P "$BUILD" -- product preview "$WORK/review01" --spec "$SPEC" --look "$LOOK" --action "$ACTION" --camera "$CAMERA" --aspect "$ASPECT" --seconds "$SECONDS_OUT"
python3 scripts/export.py "$WORK/review01" "$WORK/review01/board.jpg" --board-only
```

- 只做质感环绕时用 `intact + orbit`。只选择微距推进时设 `macro`，让 `focus_mm` 对准目标。指定 `focus_group` 可将装好时的目标点绑定到相应部件，未指定则保持固定的世界坐标。
- 透明工业搭配拆解与多角度悬停时设 `LOOK=transparent`、`ACTION=explode`、`CAMERA=hover`。只有悬停才需 `views`，跟随各自的零件。保持整机也可以悬停，改用可见区域。用 `--frames` 指定更多审查帧，检查每次转场，缩短时长时可减少落点。
- 内置 `switch` 和 `speaker` 各自保留已编排的动画与联动。替换 `product` 为示例名，去掉 `--spec`、`--look`、`--action`、`--camera`。五机位经典样例见[原模板](workflow.md)。

用户确认后沿用完全相同的描述和选项。更改材料或镜头后先更新预览。只检查工程可将下方 `render` 改为 `scene` 并跳过导出。

```bash
blender -b --factory-startup --python-exit-code 1 -P "$BUILD" -- product render "$WORK/final01" --spec "$SPEC" --look "$LOOK" --action "$ACTION" --camera "$CAMERA" --aspect "$ASPECT" --seconds "$SECONDS_OUT" --width "$WIDTH" --samples 32
blender -b --disable-autoexec "$WORK/final01/product.blend" --python-exit-code 1 -P scripts/check_transparent.py
python3 scripts/export.py "$WORK/final01/frames" "$WORK/final01/product.mp4"
```

`--width` 为原生横向像素，宽高均需为偶数。横版 4K 用 16:9、3840，竖版用 9:16、2160，方形用 1:1、3840，3:4 封面可用 2880 × 3840。默认自动选设备，必要时用 `--device CPU`。导出脚本读取 `shot.json` 校验帧数和尺寸，默认 H.264，10 位 HEVC 加 `--hevc`。需带 libx264 或 libx265 的 FFmpeg。数字检查之外还要看真实画面和整段运动。

## 维护目录

[选项目录](../assets/transparent/catalog.json)是制作与[离线选择页](../scripts/choose.py)的共同数据源。保留已有 ID 和代码，每次只扩充一类。不要给风格写入拆装或镜头默认值。

1. 新风格在 `looks` 添加名称、简述、同一机位实渲图和材质角色。复用已存在的物性或同时扩充 [finish.py](../assets/transparent/finish.py) 与 [product.py](../assets/transparent/product.py)。把真实对比图放进 `references`，同步更新技能中的展示说明。
2. 新镜头在 `cameras` 复用路径并调节参数，或在 [sequence.py](../assets/transparent/sequence.py) 实现新轨迹，在产品脚本中提供所需锚点。分别测试整机和拆装状态，确认不会带动模型。
3. 新动作在 `actions` 定义固定状态或拆装、工作和停看时间，给四个不同的 `review` 采样点。时间比例从 0 到 1。新动作规律同步补充运动计算及[校验](../scripts/check_transparent.py)。
4. 使用同一产品对比不同材质，核对静帧和无动画模型、已有工程换材质、整机运镜、拆解悬停及首尾归位。用 `python3 scripts/choose.py "$WORK/choose.html"` 重新生成离线选择页。页面根据目录生成指令，实际渲染仍由助手执行。
