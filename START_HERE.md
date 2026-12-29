# First Windows setup for the assistant

Work directly. Use plain English. Never run setup at startup. Confirm the operating system first.

## Get the real files

If you were given only the GitHub link, read each file as raw text from `https://raw.githubusercontent.com/brycegordon101-rgb/ai-gamedev-starter-kit/main/` plus its name, such as `INSTALL.md` or `setups/codex-only.md`. If your web tool returns a summary, print the text in the terminal instead. `(Invoke-WebRequest -UseBasicParsing "<address>").Content` shows it without saving anything. You don’t need Git or a download to make the plan. If the user already has the kit folder, read it there.

Include one step in the plan to save a copy of the [kit ZIP](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/archive/refs/heads/main.zip) in a new dated folder under `Toolkit\Kit`. Read it, never run it.

## 1. Look first. Change nothing.

- **Mac or other non-Windows system** — Say “This setup needs a Windows PC.” Stop.
- **Windows without local access** — Say “I can’t install things from here. Open the Claude Code or Codex app on your Windows PC and paste the same message there.” Stop.
- Read [WORKFLOW.md](WORKFLOW.md) from this kit. In [INSTALL.md](INSTALL.md), read only the sections this page links to. The rest is for custom setups. If a required guide is missing or unreadable, name it and stop.
- Check [PowerShell mode](INSTALL.md#powershell-on-windows) before commands. Inspect Windows compatibility, processor, free space, existing tools, templates and private records in `%USERPROFILE%\GameDev\Toolkit` or the configured folder. Reuse working tools.
- Read only relevant non-secret details and public kit or publisher information. No writes, software downloads, launches or connection tests before approval.
- Spend **zero money and zero credits**. Skip plugins, delegation, trials, new accounts, paid services and uploads. Users handle sign-ins and Windows prompts privately. Never ask for passwords, keys or codes.

## 2. Ask in one message, then wait

> 1. Would you like a 2D game, a 3D game, art or another asset, like a sound? I’ll default to a tiny 2D game.
> 2. Do you want this assistant only or both Claude Code and Codex? I’ll default to this one.
> 3. Should the rules apply to just the starter folder or all your game projects? I’ll default to the starter only.
>
> “Use the defaults” answers all three.

For games use [Godot](https://godotengine.org/download/windows/) standard and matching export templates, the files that package a game. Add [Blender](https://www.blender.org/download/) for 3D. For assets only, choose one editor such as [Pixelorama](https://github.com/Orama-Interactive/Pixelorama/releases) for pixel art, [Inkscape](https://inkscape.org/release/) for icons, [Krita](https://krita.org/en/download/) for painting, Blender for models or [Audacity](https://github.com/audacity/audacity) for sound. Defer extras including Git and the large [local sound tools](INSTALL.md#local-sound-and-music).

## 3. Give one plan and wait for one yes

Choose an unused private folder such as `%USERPROFILE%\GameDev\Projects\FirstGame`. Resume only if prior records and files identify the starter and the user approves that exact folder. Never target the kit or an unrelated working folder.

Read the [Claude](setups/claude-only.md), [Codex](setups/codex-only.md) or [combined](setups/claude-and-codex.md) guide. [Inspect instructions and plan the merge](INSTALL.md#plan-the-instruction-merge) now. Compare existing files, markers, imports and overrides. Flag damage or conflicts.

Check stable releases and sizes with publishers. Defer program downloads you can’t verify. The kit ZIP is under 1 MB and needs no fingerprint. For Godot 4.8, unpacked files take about 2.2 GB. Allow 5 GB free with temporary files. Show one plan covering

- Exact starter and toolkit paths, files affected, proposed merge and backups.
- Tools reused or changed, official links, versions, each download size and total, space available and needed including temporary files.
- Sample, tests, Windows prompts, zero setup budget and separate assistant usage. Say that building and testing the starter uses the most of a plan’s limit, and offer to stop after installing the tools.

Ask **“Shall I go ahead with this plan?”** Wait for an explicit yes. Defaults don’t authorize changes. Ask again only for new scope or unexpected conflicts.

## 4. Carry out only the approved plan

Follow [file protection and recovery](INSTALL.md#2-protect-files-before-changing-anything) for every edit. Create the approved starter before adding project rules. Recheck paths and stop on conflicts. Keep the toolkit outside the kit. Record changes and undo steps in `Reports\RECOVERY.md`.

For games follow [portable Godot checks](INSTALL.md#portable-godot-on-windows). Check editor and templates independently. For other editors follow publisher instructions, verify signatures or file fingerprints and check startup. Never bypass security or run remote scripts.

## 5. Save instructions and finish a sample

Follow [the full save and recovery procedure](INSTALL.md#4-save-local-results-and-register-the-workflow) now and after testing. Preserve customized `WORKFLOW.md` and notes. Stop on malformed `tools.json` or duplicate keys. Validate temporary `tools.json` and `TOOLS.md` before replacing either. Reopen both. Apply the approved block and any missing import once. Never register setup guides.

**Game.** Make an original one-screen basket game. Show Left and Right to move, a falling star, catch and miss messages, and Space to retry. For 3D export a Blender shape as a GLB (a 3D model file), import it into Godot and visually check it in the running game.

1. From the `project.godot` folder run `& $Godot --headless --path . --import` then `& $Godot --path .`. Check messages and `$LASTEXITCODE` after each command.
2. In a development-only scene, fix the star’s path. Replay the same actions the game polls using [`Input.action_press` and `action_release`](https://docs.godotengine.org/en/stable/classes/class_input.html). Check visible movement both ways, a catch, a reset, a miss and another reset. Remove the replay and test files from the release.
3. Create a Windows Desktop preset for the target processor. [Export](WORKFLOW.md#evidence-and-handoff) to a separate build folder. Skip optional test tools. Keep any `.pck` data file beside the game. Launch outside the editor and repeat the controls check.

If the export opens but input can’t be tested, report **“launched, controls untested”**. Offer this check. “Use the arrows to catch the star. Look for ‘Caught’. Press Space for a new round. Move away until ‘Missed’ appears. Press Space to restart again.”

**Asset only.** Skip the game. Save editable source and a finished example. Reopen and check it in the requested format. For a transparent star icon inspect the PNG on light and dark backgrounds.

## 6. Hand it over

Separate launch, visual checks, automated input and human play. Mark automatic loading pending for each assistant until a fresh session confirms both file reads. Offer the user one optional check. Open a new chat in the starter folder and ask “What engine and rules will you use here?” The longer tests in the setup guides are for custom setups.

Give locations, controls, fresh chat steps in the starter folder, undo instructions and a way to resume unfinished checks. Suggest three relevant prompts and offer the [optional briefs](README.md#after-setup).
