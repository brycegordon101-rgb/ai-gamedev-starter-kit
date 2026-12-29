# AI Game Dev Starter Kit

Make a first game or a single game asset with Claude Code, Codex, or both. An asset is a piece of a game, such as a character, icon or sound. This kit gives you instructions for a local AI assistant, two offline game briefs and a [tool list with test results](TOOLS.md). It contains no software installers or game engine.

**Read [INSTALL.md](INSTALL.md) before letting an AI run it.** Setup can download software, connect tools to an assistant and change instructions that apply across projects. Choose what to allow. The default spending limit is zero, including service credits.

## Before you start

A client is the app where you talk to your assistant. If you need one, follow the official instructions for [Claude Code](https://code.claude.com/docs/en/setup) or [Codex](https://github.com/openai/codex). Sign in privately with existing authorized access. This setup cannot create accounts or authorize payments. You can read the guides and fill out the briefs without signing in.

## Quick start

1. Download or save this folder. Keep it separate from your game projects and private toolkit.
2. Pick one setup below. You can start with one assistant and use the [workflow](WORKFLOW.md) in a single chat without changing any settings.
3. Read the [install guide](INSTALL.md) and [short tool list](TOOLS.md#start-with-just-these). For setup, open a local session on your PC. Attach the downloaded guides named in the install prompt or point the assistant to the folder. Send the completed prompt. Start with the smallest selection for your task.
4. If you enabled automatic instructions, use the prompts in your setup guide to test them in new chats. Try one small project in an empty folder. You can use the example below or [start from a brief](#start-from-a-brief).
5. Ask to see what ran. For a game, play one round and restart in the exported build (the game you can open outside the editor). For an asset, open it in its intended app. Check [known problems](KNOWN_PROBLEMS.md) if a step fails.

## Choose your setup

| If you use | How the work is split |
| --- | --- |
| [Claude and Codex](setups/claude-and-codex.md) | Claude plans and reviews. Codex does approved assignments. |
| [Claude only](setups/claude-only.md) | Claude plans, builds and checks its work. This setup is untested. |
| [Codex only](setups/codex-only.md) | Codex works directly from your request. |

### Try one interaction

> Build a one-screen game where I move a basket to catch one falling star. Show a win or a miss and let me retry with Space. Use simple shapes. Spend nothing. Test both outcomes and tell me how to play.

For an asset, try “Make one original transparent key icon. Check it at 32 pixels on light and dark backgrounds. Give me the editable source and a PNG.”

### Start from a brief

Markdown (`.md`) is plain text with simple formatting marks. Read either brief on GitHub, then copy it into any text editor or your assistant’s chat.

- [Incremental or idle game brief](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/blob/main/templates/Incremental_Game_Brief.md) for games where resources grow over time.
- [Roguelike or roguelite brief](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/blob/main/templates/Roguelike_Game_Brief.md) for games built around repeated attempts called runs.

Start with the 10 essentials. Skip any question. Keep your copy private and give it to your assistant. If you leave the first step blank, the assistant should write a plan and wait for your approval before editing files.

**Optional fill-in forms.** Open the [incremental or idle form](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/templates/Incremental_Game_Brief.html) or [roguelike or roguelite form](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/templates/Roguelike_Game_Brief.html) in your browser. Your answers stay in your browser and are not sent anywhere. To work offline, download the [incremental or idle file](templates/Incremental_Game_Brief.html) or [roguelike or roguelite file](templates/Roguelike_Game_Brief.html) and open it. GitHub shows those files as code. Use **Save editable copy** before closing. The forms do not autosave. Open **Review & export**, then choose **Save brief (.md)** or **Copy brief** to share your answers with your assistant.

## What was tested

Tested on one Windows 11 PC with an NVIDIA GPU in December 2026. Versions and setup steps can change. The results describe the original checks. The public instructions and sample prompts have been generalized since then, and nobody has run a fresh setup from this version yet. Some checks covered only startup or a small example. The Windows game test used automated input. Nobody assessed the sound by ear in that test.

Shared as is, without support. The [MIT licence](LICENSE) covers this kit. Linked tools, skills, models and assets keep their own licences. Check the publisher before using or distributing them.
