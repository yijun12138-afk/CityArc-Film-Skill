![CityArc](art/banner.svg)

<div align="center">

**One place. A thousand stories. One arc.**

[Download skill](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/cityarc-film.zip) · [Wuzhou film](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/Wuzhou.mp4) · [Hangzhou film](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/Hangzhou.mp4) · [中文](README.md)

</div>

# CityArc Film Skill

Name a city or a province. A host agent researches its landmarks, crafts and landscape, then follows one shape through a sequence of match cuts. A fishing net opens over the Xi River. The curve becomes a tea field, a piece of granite, then the rim of a cup. The title returns over the opening shot.

<div align="center"><img src="examples/wuzhou/film.gif" width="600" alt="Silent animated preview of the Wuzhou film"></div>

The default film runs **20.05 seconds at 60 fps**. Each project delivers a 2560×1440 master, a 1080p share copy, a JPEG cover and an offline HTML viewer with 39 clickable cues.

## Install and ask

Unzip the [small skill package](https://github.com/yijun12138-afk/CityArc-Film-Skill/releases/download/v1.0.1/cityarc-film.zip) into [Codex user skills](https://developers.openai.com/codex/skills/) at `~/.agents/skills/` or [Claude Code personal skills](https://code.claude.com/docs/en/skills) at `~/.claude/skills/`. The resulting path should end in `cityarc-film/SKILL.md`.

Alternatively, clone the complete examples and install from the repository.

```sh
git clone https://github.com/yijun12138-afk/CityArc-Film-Skill.git
cd CityArc-Film-Skill
python install.py codex
```

For Claude Code replace `codex` with `claude`. The installer copies only the skill and license and refuses to overwrite an existing installation. Open a fresh session and try one of these requests.

> $cityarc-film Hangzhou

> Use CityArc to make a film about Yunnan. Follow ripples on Dian Lake through terraces, silver jewelry and a pressed tea cake. End on the province name.

> /cityarc-film Chongqing, 4K, using my attached track

The host needs local command execution, research tools, and image generation or usable local plates. Image generation may use your provider's quota. The agent handles research, image creation and art direction. The local renderer reads a completed storyboard. Both examples ship with plates for offline rendering after setup. The default typography uses Chinese and English. The agent-facing production notes are in Chinese.

## Run an example

Use Python 3.10+ and a CJK font. From the full checkout, on macOS or Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r cityarc-film/requirements-gpu.txt
.venv/bin/python cityarc-film/scripts/cityarc.py doctor
.venv/bin/python cityarc-film/scripts/cityarc.py render examples/wuzhou/storyboard.json --out exports/wuzhou
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r cityarc-film/requirements-gpu.txt
.\.venv\Scripts\python.exe cityarc-film/scripts/cityarc.py doctor
.\.venv\Scripts\python.exe cityarc-film/scripts/cityarc.py render examples/hangzhou/storyboard.json --out exports/hangzhou
```

- Use `requirements.txt` and `--engine cpu --size draft` for a portable 640×360 test with simpler lighting, motion and geometry. Use `--engine gl` for the full OpenGL 3.3 compositor. Pass the same engine to proof and render.
- Set `CITYARC_FONT` to a CJK font path if auto-detection fails. Set `IMAGEIO_FFMPEG_EXE` to your FFmpeg binary if your platform lacks a bundled encoder.
- `new` creates a storyboard scaffold. Edit it with researched subjects and bilingual labels, run `prompts`, provide images at the requested paths, run `check` and inspect `proof`. The [skill](cityarc-film/SKILL.md) walks an agent through this workflow.
- `--audio music.wav --sync` uses local attacks to nudge interior cuts. `--audio reference.mp4 --start 2.84` extracts a local excerpt. Without an override, all cities use the same [reference music](cityarc-film/assets/reference.m4a) as the original Wuzhou cut. The renderer copies the 48 kHz stereo AAC stream and compares decoded audio samples in both exports. The skill includes the excerpt and preserves all 39 shot timings.
- The renderer caches individual shots in the destination's .cityarc folder. Use `--replace` to update your own outputs. Check the report, captions, local accuracy and loop seam before delivery.

## Inside two productions

[Wuzhou storyboard](examples/wuzhou/) · [Hangzhou storyboard](examples/hangzhou/)

![Hangzhou contact sheet](examples/hangzhou/preview.jpg)

The compositor projects close-ups onto a shared curve. A second pass handles color, texture and type. Both example films were rendered on Windows with NVIDIA OpenGL and checked at 1440p and 1080p. CPU draft rendering was also tested. Other platforms and full Claude Code generation remain unverified.

An independent community project inspired by the visual rhythm of Anthropic launch films. See the [MIT license](LICENSE), [asset notes](ASSETS.md) and [contribution guide](CONTRIBUTING.md). Generated scenes interpret real locations artistically.
