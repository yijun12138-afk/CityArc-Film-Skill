# 贡献指南 · Contributing

欢迎补充地方资料、镜头动作、跨平台适配和有明确来源的示例。提交前请检查公开内容。

1. 新城市放入 examples 下的独立目录，使用相对路径。记录图片与地方事实来源，说明生成或授权方式。保留分镜和预览即可。完整影片适合放入版本附件。
2. 新效果保留原时间轴的循环点，补充 [动作词典](cityarc-film/references/effects.md)，说明 CPU 上的实际表现。避免依赖本机字体名或 GPU 型号。
3. 在已装依赖的环境执行以下检查，目检分镜，涉及渲染的修改请实际导出短片并检查两个版本。

```sh
python -m unittest discover -s tests -v
python cityarc-film/scripts/cityarc.py check examples/wuzhou/storyboard.json
python cityarc-film/scripts/cityarc.py proof examples/hangzhou/storyboard.json --engine cpu --out proof.jpg
python cityarc-film/scripts/cityarc.py render examples/hangzhou/storyboard.json --engine cpu --size draft --out exports/test
```

4. 检查 git diff，排除个人文件、凭据、未经许可的音乐和原始录屏。说明测试系统、Python 版本、引擎和复现命令。

For a new example, include provenance, a relative-path storyboard and a preview. For renderer changes, describe CPU behavior, run the checks above, and report your platform and reproduction steps. Keep credentials, private recordings and unlicensed tracks out of commits.
