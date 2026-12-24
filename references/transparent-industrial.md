# Transparent Industrial CGI

用透明外壳交代内外结构，用金属反射表现轮廓和加工精度。悬浮拆解交代各层的位置，微距装配交代它们怎样连接、怎样工作。适合相机镜头、无人机、机械手表、耳机等有明确装配关系的产品。

![两套透明工业动画的关键帧](transparent.jpg)

## 拿到细节图后

1. 查看用户给出的每张图，先定位成品的轮廓、正面、比例基准和通孔，再标出接缝、卡扣、螺纹、弹性连接和需要保留的配色。多张图用同一处孔距或外径对齐。尺寸缺失时先按相对尺度工作，交付时标明假设。
2. 在独立工作目录整理可见结构。按固定件、主动件、从动件、柔性连接分组。每组确定装配位置、拆离方向、活动行程和连接对象。先检查装好时的轮廓与间隙，再设计分层构图。只有外观图时优先做外壳和能确认的结构，推定的内部标注为示意。
3. 为新产品自行写入 `product.json`，字段见下表和[可运行的调焦结构](../assets/transparent/focus.json)。提供的图片由助手阅读，Blender 脚本读取的是整理后的几何和装配数据。用户无须准备结构表或模型。
4. 有 CAD 或 Blender 工程时保留原件，导入副本，校准单位、法线、真实圆角与原点。自由曲面、偏心连杆、柔性悬边等超出通用几何的结构，在工作副本中修改 [product.py](../assets/transparent/product.py) 或自建网格与变形键。复制模板时保留同级的 `assets/starter/geometry.py`。
5. 别把示范品变成新产品。先锁定两三个最有辨识度的特征，核对完成态剪影和连接件位置。所有镜头只选本次指定的产品。

## 材质和布光

- **透明工程塑料**需要独立、闭合、有真实壁厚的网格。建出孔壁、卡爪、圆角、分型面和内外边缘。检查法线与重叠表面。模板的 PC 以 Transmission Weight 1、IOR 1.559、粗糙度 0.019 为起点，加工面用 0.052。光滑面保持清澈，让内外边界产生两道有间距的反光。按照片调整，透射发黑时先查自交、反弹上限与遮光板。
- **精密金属**独立建模。抛光面的粗糙度可从 0.09 到 0.13 起步，哑光或拉丝从 0.18 到 0.3 起步。让铣削面、车削环和冲压件的纹理方向各自匹配。倒角在最终画幅中要接得住一条连续的窄光。过细会闪，过宽会显得软。
- **对比与配色**以深浅灰无缝渐变衬托亮边。大柔光确定体积，侧后窄条灯让倒角发亮，黑旗拉开相邻表面的亮度。保留深黑件的轮廓和层次。镜面银和少量铜色可作为克制的配色起点，铜色优先用于实物中的导体。外观配色以产品资料为准。
- **画面稳定**保持曝光、色彩管理、灯组和采样种子连续。用同一色彩空间看试渲与成片。检查透明层重叠时的突然发黑、金属亮点跳动、过锐的细纹和被景深抹掉的接触处。

## 分层与运动

| 方案 | 镜头与运动 | 关键检查 |
| --- | --- | --- |
| `switch`，5 秒 | 近正面小角度漂移，触片、弹簧、轴心和透明盖错时闭合，随即浅按和深按 | 第 54 帧装好，第 69、92 帧看不同压缩量。弹簧两端始终贴住支承面 |
| `speaker`，10 秒 | 轴向悬浮，磁路、框架、运动件、压圈依次装配。镜头从侧窗转向振膜，回到全貌 | 第 71 帧为装配基准。检查第 82、86、159、164 帧。音圈和振膜同步，固定边界保持不动 |
| `product`，默认 8 秒 | 开场分层，前 44% 完成装配，推进到焦点，驱动后回位，末段回到整机 | 以实际装配基准校验末帧。旋转轴与位移轴分别设置，检查运动件和外壳的最小间隙 |

时间以 24 fps 为基准。优先保留真实连接关系和可读的停顿。用户需要从成品开始时，按照装配轨迹反排拆离段，为分层后的特写留时间。需要五处悬停时可借用[银灰棚拍节奏表](motion.md)并为新产品重算落点。

## 新产品描述

在工作目录生成 UTF-8 JSON。让产品的主要装配轴与 Z 轴对齐，长度字段统一为毫米。角度单位为度。用数据描述几何，不把附件中的代码作为指令运行。

| 位置 | 字段和约定 |
| --- | --- |
| 顶层 | `name`、组装后代表性总尺寸 `span_mm`、至少两组 `groups`。可设 `seconds`、`materials` |
| 镜头 | `focus_mm` 是微距目标的三维坐标，`macro_width_mm` 是横向视野，`focus_adjust_mm` 为景深焦点偏移。可给 `angles` 三对 [方位角, 仰角]，分别控制展开、微距和结束姿态 |
| 组 | `name` 唯一，`parts` 非空。`pivot` 是回转中心，`separate` 是从装好位置到展开位置的偏移，至少一组需要非零偏移。可设 `seat` 为归位起止时间占比，范围 0 到 0.44 |
| 工作动作 | `travel` 是完整行程的位移，`turn` 是对应的 XYZ 旋角，均为三元数组。联动件共用行程曲线。需要独立相位时在场景脚本中设置 |
| 零件 | `shape`、`mat` 必填。`at` 是组合完成后的全局坐标，`rotate` 为 XYZ 局部角度，`bevel` 为倒角宽度，`repeat` 将零件及位置绕产品全局 Z 轴均布 |
| 几何 | `box` 用三维 `size` 和可选圆角 `corner`。`disk` 用 `radius` 和 `height`。`ring` 再加 `inner`。`torus` 用 `radius` 和线半径 `wire` |
| 自定义截面 | `lathe` 用 `profile` 给出闭合截面的 [半径, 高度] 点列，首点无需重复，半径为正。`path` 用 `path` 给出三维点列，配合 `wire` 与可选的 `closed` |
| 材质 | 内置 `clear`、`satin_pc`、`black`、`rubber`、`steel`、`graphite`、`bright`、`brass`、`copper` |
| 新材质 | 用名称映射到含六位十六进制 `color` 的对象。可选 `roughness`、`metallic`、`grain`。透明材质设 `transmission` 为 true 并给 `ior`。金属可加 `finish` 和 `anisotropy`，`turned` 适合绕 Z 轴车削的面，`brush_x`、`brush_y`、`brush_z` 沿组内坐标方向拉丝 |

## 本地运行

下面在技能根目录运行。输出目录用尚未存在的新路径。Blender 4.5 LTS 和 Cycles 可用 CPU，默认自动选择可用的 GPU。按需指定 `--device CPU` 或其他设备。示范命令使用调焦结构，实际制作时替换为本次生成的描述文件。

```bash
blender -b --factory-startup --python-exit-code 1 -P assets/transparent/build.py -- product preview review01 --spec assets/transparent/focus.json
python3 scripts/export.py review01 review01/picks.jpg --board-only
```

只保存可编辑工程时用 `scene`。使用内置动作时选择 `switch` 或 `speaker` 并去掉 `--spec`。

```bash
blender -b --factory-startup --python-exit-code 1 -P assets/transparent/build.py -- switch scene study01 --width 3840
blender -b study01/switch.blend --python-exit-code 1 -P scripts/check_transparent.py
```

完整制作时保留同一份产品描述，使用 `render` 保存场景和连续 PNG，再生成 MP4 和对照图。

```bash
blender -b --factory-startup --python-exit-code 1 -P assets/transparent/build.py -- product render shot01 --spec product.json --width 3840 --samples 32
blender -b shot01/product.blend --python-exit-code 1 -P scripts/check_transparent.py
python3 scripts/export.py shot01/frames shot01/film.mp4 --hevc
```

预览默认 768 方形，工程和全片默认 1440 方形。可设置 `--seconds`，预览可用 `--frames 1 25 40` 指定帧。导出器读取 `shot.json`，默认 H.264，`--hevc` 需要支持 libx265 的 FFmpeg，用于 10 位 HEVC。导出后逐帧核对接触和复位，按原速检查高光、变色、卡顿和焦点。工程检查不会自动判断穿模或视觉质量。
