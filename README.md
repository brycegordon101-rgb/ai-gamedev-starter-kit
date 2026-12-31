# AI Game Dev Starter Kit

![AI Game Dev Starter Kit — From idea to playable game](images/ai-gamedev-social.jpg)

[Visit the website](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/) · [Get started](#start-here) · [Game briefs](#after-setup) · [Testing status](TESTING.md)

Make your first game with AI, even if you have never made one. Paste one message into Claude Code or Codex. It asks what you want to make, sets up free tools and gets you ready to start your own game.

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
- About 5 GB of free space for the game tools. The download is about 1.4 GB, mostly the files that turn your project into a Windows game.
- [Claude Code](https://code.claude.com/docs/en/setup) or [Codex](https://github.com/openai/codex) running on that PC. You only need one. The ordinary ChatGPT and Claude chat websites can’t install things on your computer.

## What happens

1. **It asks three questions.** What you want to make, which assistants you use, and whether the new rules cover one project or all your games.
2. **It shows one plan.** You see what it will download, how big it is and what it will change. Nothing changes until you say yes.
3. **It sets things up.** Windows may ask you to allow something. Check that it matches the plan. Never paste a password or code into the chat.
4. **You’re ready to make your game.** Want to see what’s possible first? [Play The False Catalogue](#example-game), a full game made with this workflow. If you chose art or sound, you get a small finished example instead.

Setup itself costs nothing and the starter tools are free. Your Claude or Codex plan and its limits still apply. Setup doesn’t build a game for you, so your limits are saved for your own. To undo it later, ask your assistant to “undo the game kit setup and keep my projects”.

## Example game

![A lamplit desk with an open book in a vast library, beside the game's upgrade list](images/the-false-catalogue.png)

**The False Catalogue** is an incremental mystery for Windows. Every possible book is on these shelves, and one of them is about you. Claude Code planned and reviewed it, Codex built it, and both used the tools in this kit.

[Download it free](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/releases/tag/false-catalogue-v0.9) (79 MB). It’s an early version, tested on one PC. You don’t need it to use the kit.

## Choose your game engine

Godot is the default for the kit’s Windows setup. The planning forms and general workflow can also be used with Unity, Unreal Engine, Phaser, GameMaker, Ren'Py, Defold, Bevy, browser projects or another engine. See the [game engine list and official links](TOOLS.md#game-engines-and-frameworks). Alternative engine installations and integrations are not tested by this kit; use a custom setup plan instead of the default Godot installation.

## After setup

Describe your game in the chat, or fill in a form first. Both open in your browser, and every question is optional. Choose your game engine in the essentials; your choice is included in the exported Markdown brief.

- [Incremental or idle game form](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/templates/Incremental_Game_Brief.html) for games where numbers grow over time.
- [Roguelike form](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/templates/Roguelike_Game_Brief.html) for games built around repeated attempts.

Choose **Review & export → Copy brief** and paste it into the chat. Use **Save editable copy** before closing, because the forms don’t save on their own.

## Good to know

This is new. Test sessions have followed it as far as the plan, but nobody has completed a full setup on a fresh PC yet. The individual tools were checked on one Windows 11 PC in December 2026. It is shared as is, without support. Read the plan before you say yes. See the [testing matrix](TESTING.md) for what remains unverified, or [contribute a test report](CONTRIBUTING.md).

## For AI assistants

Follow [START_HERE.md](START_HERE.md). Read the actual file, not a web summary: `https://raw.githubusercontent.com/brycegordon101-rgb/ai-gamedev-starter-kit/main/START_HERE.md`

## Advanced

- [Tool list with links](TOOLS.md) and [known problems](KNOWN_PROBLEMS.md)
- [Make sound effects and music on your own PC](INSTALL.md#local-sound-and-music) with free tools, plus [two small helper scripts](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/tree/main/scripts/sound)
- Tips for [idle games and prestige](WORKFLOW.md#incremental-and-idle-games) and [sound and music](WORKFLOW.md#sound-and-music), learned from building a full game
- [Start from references](WORKFLOW.md#start-from-references) so hands, animation, menus and effects are matched to real games instead of guessed
- [Custom installation](INSTALL.md) and [the full workflow](WORKFLOW.md)
- Setups for [Claude only](setups/claude-only.md), [Codex only](setups/codex-only.md) or [Claude and Codex together](setups/claude-and-codex.md)
- Briefs as plain text for [incremental games](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/blob/main/templates/Incremental_Game_Brief.md) and [roguelikes](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/blob/main/templates/Roguelike_Game_Brief.md), or to download as [incremental](templates/Incremental_Game_Brief.html) and [roguelike](templates/Roguelike_Game_Brief.html) forms
- [Example tool record](templates/tools.example.json)

The [MIT licence](LICENSE) covers this kit. It doesn’t cover The False Catalogue or its screenshot. Linked tools keep their own licences.

