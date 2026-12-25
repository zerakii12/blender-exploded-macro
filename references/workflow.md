# 经典五机位模板的制作与复查

本页仅适用于既有横版 192 帧的 `assets/starter`。整机、独立换材质和自选运镜见[执行指南](production.md)。

## 准备工作副本

适用于 Blender 4.5 LTS 和 Cycles。以下示例在 macOS 或 Linux 的项目目录执行。SKILL 指向本技能根目录，也可以改为工作区里的技能路径。若 Blender 与 FFmpeg 不在 PATH，请把 BLENDER 和 FFMPEG 设置成实际的可执行文件路径。外部 Python 脚本只用标准库。

```bash
SKILL="${CODEX_HOME:-$HOME/.codex}/skills/blender-exploded-macro"
BLENDER="${BLENDER:-blender}"
export FFMPEG="${FFMPEG:-ffmpeg}"
mkdir -p iris-v01
mkdir iris-v01/source && cp -R "$SKILL/assets/starter/." iris-v01/source/
cd iris-v01
```

复制到当前产品专属的新目录。以下 `product` 默认是原创光圈模组。替换 [product.py](../assets/starter/product.py) 后才是新产品。用 `A` 或 `B` 替换命令中的 `product` 可以重建贴标机或腕表案例。B 的盘面字样在本机使用 Bodoni 72 Smallcaps Book，找不到时退回 Blender 内置字体。

## 新产品的最小改造

- [build.py](../assets/starter/build.py) 是后台入口，批次开始前将当前进程清空。只在新建的后台进程中运行。它依次加载几何、运动、选定的产品、棚景。每次输出到新目录，不覆盖已存在的输出。
- [geometry.py](../assets/starter/geometry.py) 提供 `group`、`Kit`、`ring`、`lathe`、`prism`、`screw`、`box`、`arc` 等。每个总成独立组装并调用一次 `k.build()`。局部轴旋转由 `k.local(position, matrix)` 设置，离开该部位用 `k.local()` 重置。复用真实网格时，按组导入到新场景，保持装配基准，原模型保留在原文件。
- 在 product.py 里替换示例结构、各组的 `split`、局部联动、光位和 `View` 列表。保留 `stage` 与 `product_lighting()`。后者在棚景加载后执行，可调用 `finish` 与 `moving_card`。几何与亮度的调节见 [modeling.md](modeling.md)。
- [motion.py](../assets/starter/motion.py) 中 `split(root, travel, start, end, turn)` 只接受没有既有动画或约束的顶级 XYZ Empty。平移是相对装配原点的向量，旋转以度为单位。模型子件保留本地变换。每帧先根据装配位算展开量，再调用可选的 `tweak(t)` 补充联动。
- `View(title, transition, optics, aim, focus, drift, pan)` 的区间是转场起止帧，第一项从 `(0,1)` 开始。光学六元组依次为取景宽度、方位角、仰角、画面旋角、焦距毫米数、光圈值。方位角 0° 位于 −Y，90° 位于 +X，仰角为正时从上方观察。aim 和 focus 可给世界点或 `anchor(root, local_point)`。drift 是停看期间的六字段增量，pan 是构图中心平移量。用 `widen=[(起帧,峰值帧,止帧,增加的宽度)]` 为过渡增加视野。
- 若直接编辑已有 .blend，不运行清空场景的入口。另存副本，保留现有材质、绑定和装配原点，按 [motion.md](motion.md) 配摄影机和组件动画。检验时用 `--root` 指定恢复原位的对象，排除持续运动的子件。

## 渲染与交付

```bash
"$BLENDER" -b --factory-startup --python-exit-code 1 -P source/build.py -- product preview review01
python3 "$SKILL/scripts/export.py" review01 review01/picks.jpg --board-only
"$BLENDER" -b --factory-startup --python-exit-code 1 -P source/build.py -- product preview cuts01 --width 832 --samples 8 --frames 56 96 118 138 157 174 178 192
```

第一条产出四张 960 × 540 试片。第二条将四帧拼成 2 × 2 对照图，无需整段渲染。第三条专查过渡。观察锐度、遮挡、角度区别、暗部和首尾完整度。有问题就改工作副本，换一个输出目录再试。默认先让用户确认四张预览。需要先看连续低清片时，用 render 模式加 `--width 960 --samples 12`，检查和导出也传入 `--width 960`。

```bash
"$BLENDER" -b --factory-startup --python-exit-code 1 -P source/build.py -- product render final01
"$BLENDER" -b final01/product.blend --python-exit-code 1 -P "$SKILL/scripts/check_scene.py"
python3 "$SKILL/scripts/export.py" final01/frames final01/product.mp4
```

- render 模式生成原生 2560 × 1440 工程与逐帧 PNG。只生成工程可改用 scene 模式。默认选择可用的 Cycles 设备，未找到 GPU 时回退 CPU。可指定 `--device METAL` 或 `--device CPU`。当执行环境不支持所选设备时，换用可用设备并告知实际使用的设备。
- [场景检查](../scripts/check_scene.py) 对比指定活动根节点的首尾矩阵，核对帧率、有效输出宽度、拍摄方向和基本对焦范围。自有工程可在脚本路径后追加 `-- --root "外壳" --root "卡扣"`，也可在根节点设置 `check_home` 自定义属性。原样例之外的工程若更改时长或规格，同步设置检查脚本的 `--frames`、`--fps`、`--width` 和 `--picks`。
- [导出脚本](../scripts/export.py) 读取 `f_0001.png` 开始的连续图像。核对输入尺寸、输出可解码帧数，生成无声 H.264 MP4 和同名关键帧 JPG。需要非默认规格时设置 `--count`、`--fps`、`--width` 和 `--picks`。导出前检查缺帧，避免把较小图像放大冒充原生渲染。
- 模板动作以 192 帧为基准。其他时长需要把动作、光位、相机、时间标记和抽帧点一并映射。只改总帧数会截断归位或延长空停。交付前从导出片复核一遍，并说明与用户要求有实际影响的差异。
