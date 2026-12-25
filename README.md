# Blender Exploded Macro

**把透明工程塑料与精密金属的质感用在你的产品上。** 上传产品图、已有模型或 Blender 工程。可以只做一张整机效果图，只换指定材质，也可以拍一条展示或拆装短片。

`$blender-exploded-macro` · Blender 4.5 LTS · Cycles

## 先看材质

两张图用同一个镜头模组、同一机位和同一组灯光渲染。只改变外壳和饰圈的材质。点击图片可看原图。

| L1 · Transparent Industrial CGI | L2 · 银灰棚拍 |
| :---: | :---: |
| [![透明工业整机效果图](references/look-transparent.jpg)](references/look-transparent.jpg) | [![银灰棚拍整机效果图](references/look-silver.jpg)](references/look-silver.jpg) |
| 高透塑料显出壁厚、金属内筒与局部铜色 | 银色表面与石墨色饰件勾出产品轮廓 |

> 用 $blender-exploded-macro 把我上传的产品做成透明工程塑料与精密金属的质感。保留整机，给我一张 3:4 效果图。

> 用 $blender-exploded-macro 只给这个 .blend 里的外壳换透明塑料，旋钮换拉丝银。保留其他材质、机位和动画，另存一份工程。

[透明工业材质指南](references/transparent-industrial.md) · [对已有模型单独换材质](references/production.md#已有工程只换材质)

## 同一种质感，两种拍法

| 保持整机 · 环绕展示 | 轴向拆解 · 多角度悬停 |
| :---: | :---: |
| ![只移动摄影机的 5 秒整机环绕](references/intact.webp) | ![分层、悬停与归位的四张试渲](references/hybrid.jpg) |
| [5 秒实渲动图](references/intact.webp) · [四张静帧](references/intact.jpg) | [整机、展开、悬停、回装](references/hybrid.jpg) |

风格决定表面、反射、折射和用光。动作决定零件是否移动。运镜决定观众从哪里看。每一项可以单独修改。

| 选项 | 目前支持 |
| --- | --- |
| 视觉风格 | 透明工业、银灰棚拍，也可沿用原产品材质 |
| 产品动作 | 保持整机、悬浮装配、轴向拆解与归位 |
| 摄影机 | 整机环绕、微距推进、多角度悬停 |
| 交付 | 效果图、仅模型或材质、视频或动画工程 |

> 用 $blender-exploded-macro 做一条 8 秒的透明工业风格耳机短片。保持整机，从充电盒边缘推到转轴，再停在耳机触点，最后拉回全貌。先给我四帧确认。

> 用 $blender-exploded-macro 做一个透明工业风格的机械腕表。先正面读盘，再沿表盘轴分层拆开。用多角度悬停依次看表冠、轮系和背透，最后回到整机。

## 上传产品后会发生什么

1. **看资料。** 上传产品细节图即可开始。说明要单图、模型、整机视频或拆装动画。多角度拍摄时，助手会提示最有用的补充视角。需要准确表现内部时再补机芯图、剖面、连接特写或 CAD。不可见的机构需注明推定范围。
2. **看实图选材质。** 首次选风格时看到上方两张真实渲染。已指定的风格直接沿用。
3. **视频再选动作和运镜。** 默认保持整机。只换材质保留原机位和运动。静帧只需确定构图。
4. **定规格。** 常用 1:1、16:9、9:16 或 3:4，视频再定时长。只改材质时沿用原工程规格。
5. **看试渲。** 视频默认先看自己产品的四张关键帧。可修改到确认再渲染全片。静帧和模型直接检查对应成果。
6. **收成品。** 按需交付 PNG、可编辑 .blend 副本或 MP4。脚本默认输出无声视频。

## 安装和离线选择页

需要支持本地技能和 Blender 的助手。以下命令适用于首次在 macOS 或 Linux 安装。已有安装请保留个人改动后更新。

```bash
git clone https://github.com/zerakii12/blender-exploded-macro.git "${CODEX_HOME:-$HOME/.codex}/skills/blender-exploded-macro"
```

在对话里选择 `$blender-exploded-macro` 并上传资料即可。想先对比效果，也可在本地用 Python 3 生成一张独立的选择页。选择页内嵌实渲图和样片，不上传文件。选择后复制指令发给助手。

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/blender-exploded-macro/scripts/choose.py" "$HOME/product-looks.html"
```

## 直接试渲

在仓库根目录运行以下命令。每次使用新的输出目录。第一条生成无拆装整机图，第二条试渲同款产品的多角度悬停拆解，第三条拼成四帧预览。导出或拼图需要 FFmpeg。

```bash
blender -b --factory-startup --python-exit-code 1 -P assets/transparent/build.py -- product still ../still01 --spec assets/transparent/focus.json --look transparent --aspect 3:4 --width 1080
blender -b --factory-startup --python-exit-code 1 -P assets/transparent/build.py -- product preview ../review01 --spec assets/transparent/focus.json --look transparent --action explode --camera hover
python3 scripts/export.py ../review01 ../review01/board.jpg --board-only
```

助手负责读图建模。脚本读取整理后的产品几何和材质数据。示范用的调焦模组只用于测试，新产品需要建立对应几何。支持原生方形 3840 × 3840、横版 3840 × 2160 与竖版 2160 × 3840。H.264 需要 libx264，10 位 HEVC 需要 libx265。

[六步技能说明](SKILL.md) · [完整命令与扩展方式](references/production.md) · [风格、动作与镜头目录](assets/transparent/catalog.json) · [多视图建模](references/modeling.md#多视图与内部结构核对)

## 其他实渲参考

[![透明框架与精密金属的装配和特写](references/style-transparent.jpg)](references/transparent.jpg)

[![机械腕表的多角度悬停](references/style-studio.jpg)](references/frames.jpg)

[键轴和扬声器](references/transparent.jpg) · [贴标机与腕表同步动图](references/preview.webp) · [同步样片](references/timing.mp4) · [五机位节奏表](references/motion.md) · [经典模板](references/workflow.md)

## English

Attach product images or an existing Blender scene and invoke `$blender-exploded-macro`. Transparent Industrial CGI can be used on its own for a material pass, a still or a fully assembled product film. Choose surface treatment, part motion and camera movement independently. Video projects start with four rendered frames for approval. [Production and extension guide](references/production.md).
