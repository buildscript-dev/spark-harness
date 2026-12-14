# Spark Harness

A Spark-branded look for [dsh-tui](https://www.npmjs.com/package/@deepseek-harness-tui/dsh-tui), the terminal app for DeepSeek Harness (an AI coding agent). Runs on free Gemini models through OmniRoute (a local gateway for AI services).

![Spark Harness](screenshot.png)

## Setup

Needs `dsh` **0.3.0-rc.1** (rc.2 does not work), `dsh-tui` **0.21.2**, and OmniRoute running on port 20128.

1. Copy `config/cordis.patch.yml` to `~/.dsh/profiles/dsh-tui/`.
2. Set `OMNIROUTE_API_KEY` in `~/.dsh/.credentials.yaml`. Never commit this file.
3. Run `python3 spark-theme.py`. Run it again after updating dsh-tui.
4. Start `dsh-tui`.

The script keeps a `.orig` copy of every file it changes.

## Credits

This is a theme and config only. The app itself is DeepSeek Harness and dsh-tui (MIT), by their own authors.
