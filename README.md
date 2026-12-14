![CityArc · 万城一弧](art/banner.svg)

<div align="center">

**一座城，千种风物，藏进同一道弧里。**

[下载 Skill](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/cityarc-film.zip)　·　[梧州成片](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/Wuzhou.mp4)　·　[杭州成片](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/Hangzhou.mp4)　·　[English](README_EN.md)

</div>

# CityArc 城市宣传片 Skill

给出一个城市或省份的名字，让 AI 从当地找出一条弧。它可能是岑溪红花岗岩的边缘、六堡茶的杯口，也可能是杭州的一把纸伞。画面沿着这条弧切换，音乐越走越快，最后回到开头的地名。

<div align="center">

<img src="examples/wuzhou/film.gif" alt="梧州篇动态预览，白塔、醒狮、西江撒网、骑楼亮灯与六堡茶" width="600">

*梧州篇 · 无声 GIF 预览 · [带声音的 1080p 版本](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/Wuzhou.mp4)*

</div>

## 一句话开拍

安装后在支持 Skills 的智能体里输入任意一条。

> 用 $cityarc-film 做一支《重庆的弧度》。

> 做《云南的弧度》。从滇池水波转到梯田、银饰和普洱茶饼，最后回到云南。

> 用 CityArc 做《杭州的弧度》，把重点放在雨天。配乐用我给的音频，导出 4K。

默认出片 **20.05 秒 · 39 镜 · 60 fps · 16:9**。主片 2560×1440，分享版 1920×1080，另有封面和可点击跳转的离线分镜页。

创作新城市时，智能体负责联网调研、构思镜头、生成或选用图片、复核事实和画面。Python 引擎负责合成、配乐、编码和检查。**需要能执行本地命令且能获取图片的智能体**。生成新图可能消耗宿主的额度。仓库内两套案例带完整底片，可离线渲染，无需图像 API 密钥。

## 安装

**直接下载**　解压 [cityarc-film.zip](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/cityarc-film.zip)，把里面的 `cityarc-film` 文件夹放进 [Codex 的用户技能目录](https://developers.openai.com/codex/skills/) `~/.agents/skills/` 或 [Claude Code 的个人技能目录](https://code.claude.com/docs/en/skills) `~/.claude/skills/`。检查路径末尾为 `cityarc-film/SKILL.md`，打开新会话。

**从源码安装**　需要 Git、Python 3.10+。在终端执行下面三行。Claude Code 用户把最后一行的 codex 换成 claude。

```sh
git clone https://github.com/yijun12138-afk/CityArc-Film-Skill.git
cd CityArc-Film-Skill
python install.py codex
```

安装器只复制技能文件，保留已有安装。更新前先移走旧副本。首次创作时，智能体按 [运行说明](cityarc-film/references/run.md) 准备项目环境和字体。Codex 可用 `$cityarc-film 南京`，Claude Code 可用 `/cityarc-film 南京`。宿主的工具权限、图像生成和命令执行能力各不相同。

## 先跑一遍示例

以下命令在完整仓库根目录运行，使用独立 Python 环境。PowerShell 如下。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r cityarc-film/requirements-gpu.txt
.\.venv\Scripts\python.exe cityarc-film/scripts/cityarc.py doctor
.\.venv\Scripts\python.exe cityarc-film/scripts/cityarc.py render examples/wuzhou/storyboard.json --out exports/wuzhou
```

macOS 或 Linux 可以这样运行。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r cityarc-film/requirements-gpu.txt
.venv/bin/python cityarc-film/scripts/cityarc.py doctor
.venv/bin/python cityarc-film/scripts/cityarc.py render examples/hangzhou/storyboard.json --out exports/hangzhou
```

没有可用的 OpenGL 3.3 时可安装 `requirements.txt` 并加 `--engine cpu --size draft` 试跑。CPU 版简化曲面投影、局部光影和动作，草稿为 640×360。GPU 版本用 `--engine gl` 明确要求完整效果。请为 proof 和 render 选择相同的引擎。

## 两座城，一条时间轴

| | 梧州 · 广西 | 杭州 · 浙江 |
|---|---|---|
| 首尾 | 白塔、江水、掠过塔尖的鸟 | 三潭印月、薄雾、船影 |
| 动作 | 醒狮点头，西江撒网，骑楼亮灯 | 雨打伞面，御街亮灯，茶汤入盏 |
| 形状 | 岑溪红 → 砂糖橘 → 荔枝 | 荷叶 → 杨梅 → 杯沿 → 糖藕 |
| 工程 | [分镜与底片](examples/wuzhou/) | [分镜与底片](examples/hangzhou/) |
| 成片 | [Wuzhou.mp4](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/Wuzhou.mp4) | [Hangzhou.mp4](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/Hangzhou.mp4) |

<details>
<summary>展开梧州 39 镜分镜墙</summary>

![梧州 39 镜](examples/wuzhou/preview.jpg)

</details>

<details>
<summary>展开杭州 39 镜分镜墙</summary>

![杭州 39 镜](examples/hangzhou/preview.jpg)

</details>

## 技术与审美

- **匹配剪辑**　测量底片的弧顶和两侧高度，再将微距表面投影到统一的弧线上。山水和建筑保留本身的透视。详见 [构图与地方调研](cityarc-film/references/direction.md)。
- **场景联动**　OpenGL 双通道合成。第一遍绘制水波、光粒、液柱、飞鸟或网具，第二遍完成调色、颗粒和字幕。[效果词典](cityarc-film/references/effects.md) 记录了每个动作对底片的要求。
- **声音**　梧州、杭州和所有新城市共用[梧州篇原版音轨](cityarc-film/assets/reference.m4a)。默认直接复制 48 kHz AAC 立体声，保留 39 镜切点。主片、分享版都在导出后逐采样比对。只有明确要换曲时才用下列选项。用 `--audio music.wav --sync` 让剪辑点就近对齐起音，或用 `--audio reference.mp4 --start 2.84` 从本地参考片截取音频。默认音轨已随 Skill 打包，无需下载参考视频。
- **验收**　逐镜缓存、双版本全片解码、音频时长与电平、黑帧、冻结、镜内亮度突变、首尾差异。智能体还需查看实际画面，确认地域归属、读字和动作。
- **运行记录**　v1.0.1 在 Windows 上用 NVIDIA OpenGL 完成两套 1440p 全片与 1080p 分享版，也验证了 CPU 草稿。其他系统及 Claude Code 的完整生成链路尚未实测。

## 常见问题

**只输入一个地名，为什么命令行没有出片？** 地名发给装有本 Skill 的智能体。`new` 只建分镜骨架，`prompts` 写出图像提示词，`render` 需要实际底片。完整过程见 [SKILL.md](cityarc-film/SKILL.md)。

**找不到字体或 FFmpeg？** 运行 `doctor`。为 `CITYARC_FONT` 设置本机中文字体文件路径，例如 Noto Serif SC。一般由 imageio-ffmpeg 提供编码器，特殊平台可设 `IMAGEIO_FFMPEG_EXE`。

**如何修改一镜？** 改分镜或替换原图，先用 `proof` 检查。用原命令加 `--replace` 主动更新同名交付物。未变化的缓存会复用。详见 [配乐、缓存与排错](cityarc-film/references/run.md)。

## 开源与署名

项目灵感来自 Anthropic 品牌短片的弧形构图，为独立社区创作。代码和文档以 [MIT](LICENSE) 发布。示例图像由 AI 生成，建筑与地理关系为艺术化表达。[素材说明](ASSETS.md) 记录来源与使用范围。欢迎按 [贡献指南](CONTRIBUTING.md) 增加自己的城市或动作。
