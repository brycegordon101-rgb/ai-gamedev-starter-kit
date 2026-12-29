# AI Game Dev Starter Kit

Make your first game with AI, even if you have never made one. Paste one message into Claude Code or Codex. It asks what you want to make, sets up free tools and finishes with something small you can open.

## Start here

Open **Claude Code or Codex on your Windows PC**, start a session in an empty folder and paste this.

```text
Set up this game-making kit on my PC:
https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit

Read START_HERE.md from that project and follow it. Ask me what I want
to make, show me the plan, then install it after I say yes.
```

Not sure how to answer a question? Say **“use the defaults”**.

## What you need

- A Windows PC. On a Mac or Linux, this setup won’t run.
- About 5 GB of free space for a first game. The download is about 1.4 GB, mostly the files that turn your project into a Windows game.
- [Claude Code](https://code.claude.com/docs/en/setup) or [Codex](https://github.com/openai/codex) running on that PC. You only need one. The ordinary ChatGPT and Claude chat websites can’t install things on your computer.

## What happens

1. **It asks three questions.** What you want to make, which assistants you use, and whether the new rules cover one project or all your games.
2. **It shows one plan.** You see what it will download, how big it is and what it will change. Nothing changes until you say yes.
3. **It sets things up.** Windows may ask you to allow something. Check that it matches the plan. Never paste a password or code into the chat.
4. **You get something to open.** A tiny game to play, or a finished picture or sound if you chose that.

Setup itself costs nothing and the starter tools are free. Your Claude or Codex plan and its limits still apply. Building the starter game uses the most, so you can ask it to stop after installing the tools. To undo it later, ask your assistant to “undo the game kit setup and keep my projects”.

## After setup

Describe your game in the chat, or fill in a form first. Both open in your browser, and every question is optional.

- [Incremental or idle game form](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/templates/Incremental_Game_Brief.html) for games where numbers grow over time.
- [Roguelike form](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/templates/Roguelike_Game_Brief.html) for games built around repeated attempts.

Choose **Review & export → Copy brief** and paste it into the chat. Use **Save editable copy** before closing, because the forms don’t save on their own.

## Good to know

This is new. Test sessions have followed it as far as the plan, but nobody has completed a full setup on a fresh PC yet. The individual tools were checked on one Windows 11 PC in December 2026. It is shared as is, without support. Read the plan before you say yes.

## For AI assistants

Follow [START_HERE.md](START_HERE.md). Read the actual file, not a web summary: `https://raw.githubusercontent.com/brycegordon101-rgb/ai-gamedev-starter-kit/main/START_HERE.md`

## Advanced

- [Tool list with links](TOOLS.md) and [known problems](KNOWN_PROBLEMS.md)
- [Make sound effects and music on your own PC](INSTALL.md#local-sound-and-music) with free tools, plus [two small helper scripts](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/tree/main/scripts/sound)
- Tips for [idle games and prestige](WORKFLOW.md#incremental-and-idle-games) and [sound and music](WORKFLOW.md#sound-and-music), learned from building a full game
- [Custom installation](INSTALL.md) and [the full workflow](WORKFLOW.md)
- Setups for [Claude only](setups/claude-only.md), [Codex only](setups/codex-only.md) or [Claude and Codex together](setups/claude-and-codex.md)
- Briefs as plain text for [incremental games](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/blob/main/templates/Incremental_Game_Brief.md) and [roguelikes](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/blob/main/templates/Roguelike_Game_Brief.md), or to download as [incremental](templates/Incremental_Game_Brief.html) and [roguelike](templates/Roguelike_Game_Brief.html) forms
- [Example tool record](templates/tools.example.json)

The [MIT licence](LICENSE) covers this kit. Linked tools keep their own licences.
