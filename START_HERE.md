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

> 1. Would you like a 2D game, a 3D game, art or another asset, like a sound? I’ll default to the tools for a 2D game.
> 2. Do you want this assistant only or both Claude Code and Codex? I’ll default to this one.
> 3. Should the rules apply to just one project folder or all your game projects? I’ll default to one folder.
>
> “Use the defaults” answers all three.

For games without a different engine preference, use [Godot](https://godotengine.org/download/windows/) standard and matching export templates, the files that package a game. Add [Blender](https://www.blender.org/download/) for 3D. For assets only, choose one editor such as [Pixelorama](https://github.com/Orama-Interactive/Pixelorama/releases) for pixel art, [Inkscape](https://inkscape.org/release/) for icons, [Krita](https://krita.org/en/download/) for painting, Blender for models or [Audacity](https://github.com/audacity/audacity) for sound. Defer extras including Git and the large [local sound tools](INSTALL.md#local-sound-and-music).

If the user or their brief selects a different engine, do not run this Godot-specific setup as-is. See [game engine references](TOOLS.md#game-engines-and-frameworks). Offer a custom setup using official documentation and obtain approval for that plan. Alternative engine installations and integrations have not been verified by this kit; do not report them as ready until checked. If the engine is undecided, help choose before installing it.

## 3. Give one plan and wait for one yes

Choose an unused private project folder such as `%USERPROFILE%\GameDev\Projects\MyGame`. Resume only if prior records and files identify it and the user approves that exact folder. Never target the kit or an unrelated working folder.

Read the [Claude](setups/claude-only.md), [Codex](setups/codex-only.md) or [combined](setups/claude-and-codex.md) guide. [Inspect instructions and plan the merge](INSTALL.md#plan-the-instruction-merge) now. Compare existing files, markers, imports and overrides. Flag damage or conflicts.

Check stable releases and sizes with publishers. Defer program downloads you can’t verify. The kit ZIP is under 1 MB and needs no fingerprint. For Godot 4.8, unpacked files take about 2.2 GB. Allow 5 GB free with temporary files. Show one plan covering

- Exact project and toolkit paths, files affected, proposed merge and backups.
- Tools reused or changed, official links, versions, each download size and total, space available and needed including temporary files.
- Tool checks, Windows prompts, zero setup budget and separate assistant usage. For games, say that setup installs and checks the tools and does not build a game. For assets, name the small example.

Ask **“Shall I go ahead with this plan?”** Wait for an explicit yes. Defaults don’t authorize changes. Ask again only for new scope or unexpected conflicts.

## 4. Carry out only the approved plan

Follow [file protection and recovery](INSTALL.md#2-protect-files-before-changing-anything) for every edit. Create the approved project folder before adding project rules. Recheck paths and stop on conflicts. Keep the toolkit outside the kit. Record changes and undo steps in `Reports\RECOVERY.md`.

For games follow [portable Godot checks](INSTALL.md#portable-godot-on-windows). Check editor and templates independently. For other editors follow publisher instructions, verify signatures or file fingerprints and check startup. Never bypass security or run remote scripts.

## 5. Save instructions and check the tools

Follow [the full save and recovery procedure](INSTALL.md#4-save-local-results-and-register-the-workflow) now and after testing. Preserve customized `WORKFLOW.md` and notes. Stop on malformed `tools.json` or duplicate keys. Validate temporary `tools.json` and `TOOLS.md` before replacing either. Reopen both. Apply the approved block and any missing import once. Never register setup guides.

**Game.** Do not create a starter, sample or test game. The project folder holds only the approved instructions until the user asks for a game.

1. Confirm the Godot editor reports the right version and both export templates are present, using the [portable Godot checks](INSTALL.md#portable-godot-on-windows). Check messages and `$LASTEXITCODE` after each command.
2. For 3D, confirm Blender starts in the background and reports its version.
3. Report **“tools ready, export untested”**. The first real game proves the export. Use the [export and handoff checks](WORKFLOW.md#evidence-and-handoff) then.

**Example game.** Point the user to [The False Catalogue](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/releases/tag/false-catalogue-v0.9), a finished Windows game made with this workflow. It is an optional 79 MB download for them to play and look at. Do not download or run it unless they ask. It is not a template, its source is not included and the kit’s licence does not cover it.

**Asset only.** Save editable source and a finished example. Reopen and check it in the requested format. For a transparent star icon inspect the PNG on light and dark backgrounds.

## 6. Hand it over

Separate what was installed, what was checked and what is untested. Mark automatic loading pending for each assistant until a fresh session confirms both file reads. Offer the user one optional check. Open a new chat in the project folder and ask “What engine and rules will you use here?” The longer tests in the setup guides are for custom setups.

Give locations, fresh chat steps in the project folder, the example game link, undo instructions and a way to resume unfinished checks. Suggest three relevant prompts and offer the [optional briefs](README.md#after-setup). Then ask what game they would like to make. Build only what they ask for.
