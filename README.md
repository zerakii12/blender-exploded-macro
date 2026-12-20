# Blender Exploded Macro

用 Blender 制作多机位产品拆解短片。先让观众看清产品，再沿装配方向分开零件，用五个近景交代结构，最后在镜头回拉时完成组装。

**Blender 4.5 LTS · Cycles · 2560 × 1440 · 24 fps · 8 秒**

![贴标机与机械腕表同步展开，从五处微距特写回到整机](references/preview.webp)

[播放同步样片](references/timing.mp4) · [查看 16 张关键帧](references/frames.jpg) · [阅读技能说明](SKILL.md)

## 快速开始

将仓库放到本地技能目录。需要 Blender 4.5 LTS、Python 3 和带 libx264 的 FFmpeg。以下命令适用于 macOS 和 Linux。

```bash
git clone https://github.com/xuxufei12/blender-exploded-macro.git "${CODEX_HOME:-$HOME/.codex}/skills/blender-exploded-macro"
```

在新对话中输入产品和希望看到的细节。比如先试这条指令。

> 用 $blender-exploded-macro 做一条机械腕表拆解广告。先抽出表冠，再依次展开表镜、表盘和机芯。侧拍齿轮，翻到背透，最后拉回完整腕表。先给我看八张关键帧，确认后再渲染。

首次试做可以用这个仓库里的光圈模组。在仓库根目录执行以下命令。把 `product` 换成 `A` 或 `B` 即可查看另外两套示例。

```bash
blender -b --factory-startup --python-exit-code 1 -P assets/starter/build.py -- product preview review01
python3 scripts/export.py review01 review01/picks.jpg --board-only
```

打开 `review01/picks.jpg` 检查构图。制作新产品时，需在工作副本中替换几何、装配关系、焦点和灯位。[完整渲染和导出流程](references/workflow.md)包含 CPU 与 GPU 选项、独立工程和逐帧检查命令。

## 这套镜头怎样工作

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

## 示例与来源

运镜研究参考了 Frantic 的 [Pathfinder Edge](https://www.wearefrantic.com/portfolio/avery-dennison/)。这里的贴标机、虚构品牌 SEVRA 腕表和光圈模组均由 Blender 脚本生成。仓库内的演示是本地渲染的无声画面，不含参考广告的原片或原声。隐藏机构用于视觉演示，不作加工依据。

## English

A Blender and Codex skill for product films with an exploded overview, five macro camera moves and a return to the assembled product. The [starter scenes](assets/starter/) include a label printer, a mechanical watch and an iris module. Use `preview` for keyframes, `scene` for an editable Blender project or `render` for the full PNG sequence. Render settings default to 24 fps and 2560 × 1440. The MP4 exporter produces silent video.
