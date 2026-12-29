# Advanced Windows setup

<a id="one-time-windows-setup"></a>

**First time here?** Paste the [README message](README.md) into your local assistant. It follows the [first setup](START_HERE.md).

Use this guide if you want to choose individual tools, connections or tests. This separate route uses a disposable test project. Setup can install programs, run third-party code and edit instructions for future sessions. Review the [tool list](TOOLS.md) or give [WORKFLOW.md](WORKFLOW.md) to an assistant for one project without installing anything.

## Before you start

Use an assistant app (a client) on the PC you want to set up. If needed, get [Claude Code from Anthropic](https://code.claude.com/docs/en/setup) or [Codex from OpenAI](https://github.com/openai/codex). For the combined setup, you can start in Claude Code. Sign in privately using existing authorized access. Setup cannot create an account or authorize payment. Never paste sign-in codes or keys in chat.

Open a local session. Give the assistant the GitHub link or a downloaded copy of the kit. It should read the full files, not a web summary, and stop if a required file cannot be read. Keep your private inventory separate.

### A few useful terms

- **GDScript** is Godot’s programming language. **GUT** (Godot Unit Test) checks small parts of a game. **GDScript Toolkit** checks code and formatting.
- A **command-line interface (CLI)** lets you type commands in a terminal. A **package** is a bundle of code. **pip** installs Python packages. **npm** manages Node.js packages. **npx** runs package commands and may download code.
- A **node** is one building block in a scene or a visual workflow. A **rig** controls a model’s pose. **GLB** is a binary file for 3D models and animations. **VRM** is a file format for humanoid avatars.
- A **plugin** adds features to an app. A **skill** gives an assistant instructions. A **bridge** connects two programs. **Delegation** means asking another assistant to do part of the work.

## Decide what to allow

Choose [Claude and Codex](setups/claude-and-codex.md), [Claude only](setups/claude-only.md) or [Codex only](setups/codex-only.md). Choose a small selection below. Add individual extras by name. Choose whether to enable automatic instructions for your user profile, one project or neither.

| Goal | Suggested selection |
| --- | --- |
| First PC game | Chosen assistant, Godot standard, matching export templates and optionally Git |
| Repeatable game tests | Add GUT for small rule tests and GDScript Toolkit for code checks |
| First 2D asset | Pick one of Krita, Inkscape or Pixelorama |
| First 3D asset | Blender. Add the validator for 3D file checks and Godot only for an engine test |
| Look around first | Inventory only. No installs, downloads or settings changes |

If you choose project-only instructions, name the destination project folder. Keep those instructions outside the downloaded kit. Replace the brackets in this prompt. Skip anything you don't want.

> Read INSTALL.md once, WORKFLOW.md, TOOLS.md and the chosen setup guide. My setup is [choice]. My tools are [selection]. Automatic instructions are [user / project / off]. Start with read-only checks. You may read the public kit and publisher details online, including download sizes. Propose changes and tests. Wait for my approval before making changes, downloading software, running setup commands, testing connections or delegating. Then install and verify only that selection on this PC. Make secret-free backups before each edit. Keep all local records private. Spend zero money and zero credits. Use disposable tests only.

The rest of this guide is for the assistant. For an unclear or inspection-only selection, report findings in chat and stop before any changes. On other systems, explain that this setup needs Windows and stop. Never register this installer as a startup rule.

## 1. Inspect the local environment

Start with the [shell check](#powershell-on-windows). Complete the [merge review](#plan-the-instruction-merge) before presenting the plan.

**Keep inspection read-only.** Check local file details, versions, earlier toolkit records and non-secret settings. You may read the public kit and official publisher pages, release listings and file sizes online without saving files or sending private data. Respect any stricter offline request. Do not launch apps, run installers or setup commands, test connections, delegate, download software or write files. Leave credentials and account data alone.

- Confirm the session reaches the intended PC. If it runs in a remote sandbox, explain the limitation and stop before installing. Identify native Windows or Windows Subsystem for Linux (WSL). Prefer native Windows for editors and graphics. Verify paths in the shell that will actually run them.
- Check Windows compatibility, processor architecture, graphics processor (GPU), video memory, disk space, shell, existing editors, runtimes, command paths, relevant settings and skills. Reuse working installations. Preserve project versions, user work, account settings and authentication stores.
- Check the chosen [setup](README.md#advanced) against local program paths and installed plugin records. Mark anything that needs a live test as pending.
- **Budget is zero.** Use only existing access that fits that limit. No subscriptions, trials, purchases, paid plugins, metered calls, credit jobs, paid hosting, top-ups, uploads or new accounts. Skip tasks that would incur a charge. No camera, microphone, streaming setup or unrelated tools. Tripo and Spine are optional. Never assume access to either.

### PowerShell on Windows

Check `$ExecutionContext.SessionState.LanguageMode` first. If it fails or isn’t `FullLanguage`, use only allowed checks and the [manual Godot route](#portable-godot-on-windows). Never change [language restrictions](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_language_modes?view=powershell-5.1). For public lookups in Windows PowerShell 5.1 use [`Invoke-WebRequest -UseBasicParsing`](https://support.microsoft.com/en-us/servicing/os/windows/2025/12/powershell-5-1-invoke-webrequest-preventing-script-execution-from-web-content). Read responses in memory. Never execute them.

### Plan the instruction merge

Before asking for approval, resolve the exact private toolkit and project paths. For project rules, choose an unused private folder or identify an existing one from its records and contents. Show the exact destination and get approval for reuse in the plan. For advanced setup only, the user can name another project. Never target the kit or assume the current folder is the project.

1. Compare existing `WORKFLOW.md`, `tools.json` and `TOOLS.md` with the proposed changes. Check for invalid data, duplicate keys and interrupted edits. Preserve custom rules and notes. Never replace a customized workflow wholesale.
2. For automatic rules inspect active profile and project instructions, inherited rules, marker pairs, [Claude imports](https://code.claude.com/docs/en/memory) and [Codex overrides](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Follow relevant imports relative to their files. Check which files each client actually loads. Never expose private contents.
3. Show one specific merge in the plan. Name the files, block to keep or change, any missing import and how conflicts will be handled. Reuse equivalent rules. Preserve unrelated text and existing imports. If markers are broken, repeated or conflicting, propose a targeted repair or leave registration pending. Recheck before writing. Carry out the approved merge once. Stop if the files changed or a new conflict appears.

### Get approval

Present one plan covering changes, folders, instruction files, backups, tests and any external calls or delegated work. Include official sources, versions, contents, current download sizes, disk needs, expected Windows prompts and zero setup cost. Defer unverifiable downloads. Wait for explicit approval. Ask again before expanding scope. The user handles sign-ins and Windows prompts. For inspection only, stop here.

## 2. Protect files before changing anything

Use one private toolkit outside any public repository. The default is `%USERPROFILE%\GameDev\Toolkit`. Resolve it once in PowerShell. Keep spaces in paths intact.

```powershell
$Toolkit = Join-Path $env:USERPROFILE 'GameDev\Toolkit'
```

| Private location | What goes there |
| --- | --- |
| `WORKFLOW.md` | Permanent rules, with your approved edits |
| `tools.json` and `TOOLS.md` | Actual local inventory and its readable summary |
| `Apps\` | Portable applications in versioned folders |
| `Integrations\` | Reviewed connectors, instructions and cached add-ons |
| `Envs\` | Separate Python and Node package environments |
| `Backups\` and `Reports\` | Secret-free backups, results and recovery steps |
| `Scratch\` | Disposable tests with fresh output names |

Create only missing folders within the approved scope. Keep managed applications in their supported locations. Store projects and large caches separately. Never relocate a profile or installed application. Never put a private inventory in the public kit.

Before changing an existing file, save a dated, private, **secret-free** backup. Record the original location and how to reverse the change. Never copy credentials, tokens, cookies, private links or authentication stores into backups, temporary files, reports or chat. For mixed files, use a supported settings editor and record only the non-secret fields you will change. If you cannot safely undo an edit, skip it.

Record new files and registrations separately. Recheck the original immediately before writing. Stop on conflicts. For whole-file edits, write a temporary file beside the original, validate it and replace the original in one operation. Never truncate a working file. If interrupted, compare the original, temporary file and backup. Keep the last valid version, preserve later edits and restore only affected settings. Recheck before resuming.

## 3. Install only the selection

Use the public [TOOLS.md](TOOLS.md) for publisher and repository links. A repository holds a project’s files and their history. The versions there describe a past test. Read the current publisher instructions and choose a stable release compatible with the project. Keep working older versions. Do not silently upgrade a project to match this list.

- Use normal user permissions. Check the publisher, exact package identifier and architecture for [WinGet](https://learn.microsoft.com/windows/package-manager/winget/install) or a publisher download. Prefer signed packages. Compare available checksums, which are fingerprints of the downloaded files. Never guess an identifier, pipe a remote script into a shell or disable security.
- Review each repository's licence, install scripts, dependencies, bundled programs, network use and access to files and credentials. Pin the reviewed version or revision, which means choosing that exact copy for repeatable tests. Review `SKILL.md` and the files it uses. Prefer one small installation per client. Never import a whole project's global instructions.
- If permission blocks an operation, report the specific prompt. Use a supported alternative within scope. Do not bypass restrictions. Continue independent work and record any gaps. A delegated session may need a direct session for approved changes outside its folder.

**Combined setup only.** With approval, follow the [plugin setup steps](setups/claude-and-codex.md#prepare-on-windows). The setup command can offer installation. Test one delegated read only if authorized and within budget. Specify the file and expected result. Confirm the worker and settings where shown. Report mismatches. Never silently change provider, model, reasoning or billing. Do not delegate recursively. A direct session works independently.

### Development and testing

| Selection | Action and proof |
| --- | --- |
| Git and Git LFS | Check both versions if selected. Configure large file storage only for a project that needs it. No history migration, uploads or remote fees. |
| Python and Node.js | Preserve existing versions. Test Python and pip, then Node, npm and npx as applicable. Use separate Python virtual environments (private package folders) and local Node dependencies. Check the active versions inside each. |
| [Godot](https://godotengine.org/download/windows/) | For standard Godot, follow the [portable install and checksum steps](#portable-godot-on-windows). Use the .NET edition only for C# needs. Record the console executable, the program that prints messages to a terminal. Match the exact templates under **Editor → Manage Export Templates**. Check import, then use **Project → Export** to prepare a Windows preset. |
| GUT and GDScript Toolkit | Cache a compatible GUT 9.x release for Godot 4. Put `addons/gut` in the test project. Test success, intentional failure and restored success. Install `gdtoolkit` separately. Check good and bad examples with `gdlint` and `gdformat --check`. Avoid bulk edits. |
| FFmpeg and FFprobe | Choose a Windows build linked by FFmpeg. Verify both programs. Make a short test tone and check duration, channels and sample rate. |

### Portable Godot on Windows

After approval, check the editor and export templates separately. Reuse trusted matching copies wherever installed. Check version, standard edition and processor. Keep a different or incomplete installation untouched. Plan a separate location or a backed-up repair before proceeding. Skip an unused component. For [self-contained editors](https://docs.godotengine.org/en/stable/tutorials/io/data_paths.html) use the editor’s `editor_data\export_templates` folder.

For [4.8 stable release files](https://github.com/godotengine/godot/releases/expanded_assets/4.8-stable), find each exact name and copy the 64 characters after `sha256:`. SHA-256 is a file fingerprint. These examples apply only to standard 4.8 on Windows x64.

| File | SHA-256 |
| --- | --- |
| `Godot_v4.8-stable_win64.exe.zip` | `a7e86c1dcbf8a1846f5f26c3d35a2bdd222459b5fc74c52f13f4422941e38001` |
| `Godot_v4.8-stable_export_templates.tpz` | `b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78` |

For another [release](https://github.com/godotengine/godot/releases), use its own filenames and hashes. Download only missing archives into a fresh private folder. Verify the fingerprints before extraction. For x64 check `windows_debug_x86_64.exe` and `windows_release_x86_64.exe` right beside `version.txt`. For other supported targets use [the matching processor suffix](https://github.com/godotengine/godot/blob/4.8-stable/platform/windows/export/export_plugin.cpp), such as `arm64` or `x86_32`, for both files and the export preset.

**Restricted shell or extraction blocked?** Leave policy intact. Use Windows **Extract All** for a verified editor ZIP in a fresh folder if allowed. Check the editor version. In Godot choose **Editor → Manage Export Templates** and [install from the verified TPZ file](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html) only if missing. A TPZ is a ZIP of templates. Check the installed label and both files. If verification or installation is blocked, report that step pending.

**PowerShell example for standard 4.8 x64.** Use only in `FullLanguage`. Set `$Toolkit` as above. For later commands, `$Godot` is the full path to the verified console executable. For each missing component set `$EditorZip` or `$TemplateZip` to its absolute archive path and `$EditorHash` or `$TemplateHash` to the publisher fingerprint. Save the TPZ with a `.zip` extension for `Expand-Archive`. Adapt destinations and names to detected copies before running. Create missing parent folders first. Run the two component checks separately. Stop the affected step on any error.

```powershell
$ErrorActionPreference = 'Stop'
if ($ExecutionContext.SessionState.LanguageMode -ne 'FullLanguage') { throw 'Use the manual route' }
$Version = '4.8'
$EditorDir = Join-Path $Toolkit "Apps\Godot\$Version"
$Templates = Join-Path $env:APPDATA "Godot\export_templates\$Version.stable"
$EditorName = "Godot_v$Version-stable_win64"
$Arch = 'x86_64'

function Assert-KitFile($Path) {
    if (!(Test-Path -LiteralPath $Path -PathType Leaf) -or
        (Get-Item -LiteralPath $Path).Length -eq 0) { throw "Missing or empty file: $Path" }
}
function Assert-KitEditor($Dir) {
    $Console = Join-Path $Dir "$($EditorName)_console.exe"
    Assert-KitFile (Join-Path $Dir "$EditorName.exe")
    Assert-KitFile $Console
    $Result = & $Console --version
    if ($LASTEXITCODE -ne 0 -or $Result -notlike "$Version.stable.official.*") {
        throw 'Check the editor version and edition'
    }
}
function Assert-KitTemplates($Dir) {
    $Label = Get-Content -LiteralPath (Join-Path $Dir 'version.txt') -Raw
    if ($Label.Trim() -ne "$Version.stable") { throw 'Wrong template version' }
    Assert-KitFile (Join-Path $Dir "windows_debug_$Arch.exe")
    Assert-KitFile (Join-Path $Dir "windows_release_$Arch.exe")
}
function Expand-KitStage($Zip, $Hash, $Target) {
    if ($Hash -notmatch '^[0-9a-f]{64}$' -or
        (Get-FileHash -LiteralPath $Zip -Algorithm SHA256).Hash -ne $Hash) {
        throw "Check the publisher fingerprint for $Zip"
    }
    $Stage = "$Target.stage-$([guid]::NewGuid())"
    Write-Host "Staging in $Stage"
    New-Item -ItemType Directory -Path $Stage | Out-Null
    Expand-Archive -LiteralPath $Zip -DestinationPath $Stage
    return $Stage
}
```

```powershell
if (!(Test-Path -LiteralPath $EditorDir)) {
    $Stage = Expand-KitStage $EditorZip $EditorHash $EditorDir
    Assert-KitEditor $Stage
    [IO.Directory]::Move($Stage, $EditorDir)
}
Assert-KitEditor $EditorDir
$Godot = Join-Path $EditorDir "$($EditorName)_console.exe"
```

```powershell
if (!(Test-Path -LiteralPath $Templates)) {
    $Stage = Expand-KitStage $TemplateZip $TemplateHash $Templates
    $Source = Join-Path $Stage 'templates'
    Assert-KitTemplates $Source
    [IO.Directory]::Move($Source, $Templates)
    [IO.Directory]::Delete($Stage, $false)
}
Assert-KitTemplates $Templates
```

**Recovery.** Record the planned final paths before extraction and each staging path as soon as it appears. Use the private recovery notes. Each move stays on the same drive and fails if the destination appeared during extraction. After interruption, check the final folders first. Keep valid components. Compare any leftover staging folder with the verified archive. Leave unknown files alone. Retry only the missing part with a new stage. Clean up only confirmed setup leftovers after verification. Do not claim export works until a real game has been exported and launched. During first setup, report it as untested instead of building a game.

### Art, animation and audio

| Selection | Action and proof |
| --- | --- |
| Blender and Rigify | Use a compatible stable or long-term support release. Run a background script in Blender's bundled Python. Test two key poses, generate a sample rig if selected and export a binary 3D model (GLB). |
| VRM Add-on | Check compatibility and registration after restart. Export a simple humanoid using **File → Export**. Inspect the file and [expression mappings](https://vrm.dev/en/vrm1/expression/) for the desired avatar version. Keep the camera off. |
| Khronos validator and glTF Transform | Use reviewed, pinned local Node packages. Test a good and a damaged copy. Inspect and optimize only duplicates. Compare size, geometry, validation and engine appearance. See [version caveats](KNOWN_PROBLEMS.md). |
| Material Maker | Try a tiny texture. In the editor select the Material node and **Export Material**. Check the actual PNG. Record startup separately. |
| Krita, Inkscape or Pixelorama | Create a disposable painting, vector badge or two-frame sprite. Save the editable source. Export a PNG or sheet. Check dimensions, pixels and transparent edges. |
| Pillow, NumPy and psd-tools | Test imports and package compatibility in the art environment. Combine transparent images, crop a sheet, reopen layered artwork and compare bounds and pixels. |
| Audacity or LMMS | Use a standalone build. Check startup, then import or render an original sound, export a WAV and close normally. Report separately what was heard. Skip extra stores, samples and paid plugins. |
| Comfy Desktop or portable ComfyUI | Pick one supported local route. Preserve its own environment. Apply the download rule below before fetching an archive or starting automatic downloads. Bind only to this PC. Keep external services, custom extensions and paid nodes off. Verify that only a local address is listening and that the port closes on exit. Check startup, GPU detection and shutdown separately from model use. |

**Before any model download**, check the publisher’s file list, terms and sizes. Model weights are trained model files. They can be bundled even in a portable app. The checked ComfyUI archive included six optional preview weights. Get explicit approval for the exact archive contents, download size and bundled weights, including their sizes, before downloading. If the contents or sizes are unknown or approval is missing, skip the download. Removing weights later cannot replace consent.

### Local sound and music

Skip this for a first game. It is a large optional download for people who want original sounds and music without an online service. Show the sizes and terms below, then wait for approval. Check current sizes with the publisher.

**Sound effects.** Needs a working [portable ComfyUI](https://github.com/Comfy-Org/ComfyUI) and an NVIDIA card. The tested card had 8 GB.

1. Download two files from [Comfy-Org/stable-audio-3](https://huggingface.co/Comfy-Org/stable-audio-3/tree/main). Compare each file's SHA-256 fingerprint with the one on its page.

| File | Size | Goes in |
| --- | --- | --- |
| `checkpoints/stable_audio_3_small_sfx.safetensors` | 2.27 GB | `ComfyUI\models\checkpoints` |
| `text_encoders/t5gemma_b_b_ul2.safetensors` | 1.19 GB | `ComfyUI\models\text_encoders` |

2. Start ComfyUI on this PC only. Its usual address is `http://127.0.0.1:8188`.
3. Write a `jobs.json` list and run the [sound maker script](scripts/sound/generate_sounds.py). It needs Python with no extra packages.

```powershell
python scripts\sound\generate_sounds.py out jobs.json
```

4. Play the results. Trim and level the chosen takes in Audacity or FFmpeg.

Read the [Stability AI licence](https://stability.ai/license) before selling a game that uses these sounds. Commercial use requires registration, even when it is free.

**A rough listener.** [llama.cpp](https://github.com/ggml-org/llama.cpp/releases) can run [Qwen2.5-Omni](https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF), so an assistant can ask what a sound resembles. The tested files were `Qwen2.5-Omni-7B-Q4_K_M.gguf` (4.68 GB) and `mmproj-Qwen2.5-Omni-7B-Q8_0.gguf` (1.55 GB). Close ComfyUI first. Both do not fit on an 8 GB card. From the llama.cpp folder run

```powershell
.\llama-server.exe --offline -m "<MODEL_FOLDER>\Qwen2.5-Omni-7B-Q4_K_M.gguf" --mmproj "<MODEL_FOLDER>\mmproj-Qwen2.5-Omni-7B-Q8_0.gguf" -c 4096 -np 1 --host 127.0.0.1 --port 8080
```

Then, in another window at the kit folder, use the [listener script](scripts/sound/ask_listener.py) with a WAV file and a few choices. Treat its answers as hints.

```powershell
python scripts\sound\ask_listener.py clip.wav "paper page turning, wood knock, door closing"
```

**Recorded instruments.** Download [sfizz 1.2.3](https://github.com/sfztools/sfizz/releases/tag/1.2.3) and [VSCO 2 CE 1.1.0](https://github.com/sgossner/VSCO-2-CE/releases/tag/1.1.0) (2.3 GB). Neither publisher lists a fingerprint, so record your own. The assistant writes a MIDI file, then sfizz plays it with one instrument at a time.

```powershell
.\sfizz_render.exe --sfz "<INSTRUMENT>.sfz" --midi part.mid --wav part.wav --samplerate 48000 --use-eot
```

Mix the parts afterwards. Export music loops as Ogg for Godot and listen across the join.

### Skills and live connections

A Model Context Protocol (MCP) connection lets a client call another program. Review [Codex skills](https://developers.openai.com/codex/skills/), [Claude skills](https://code.claude.com/docs/en/skills), [Codex MCP](https://developers.openai.com/codex/mcp/) or [Claude MCP](https://code.claude.com/docs/en/mcp) for the chosen client. Load specialist instructions on demand. Verify discovery and a harmless call from the actual session doing the work.

- **Godot Agent Kit** can execute GDScript without authentication. Use only for a trusted disposable project on a trusted PC. The [publisher](https://github.com/Godot4-Addons/godot-agent-kit) lists Windows as untested. Recheck before installing. Disable asset helpers and all AI helpers, including paid ones. Where supported, use Node with the absolute `mcp/server.mjs` path over standard input and output. Set the editor and project paths for that test only. At launch, verify that the bridge listens only on this PC (loopback, such as `127.0.0.1`). Stop if it accepts outside connections. Inspect the scene, send input, compare frames and check messages. Quit the test game and stop the server. Confirm the test processes exited and their ports closed. Remove the bridge and its startup entries. Reimport and rerun without it. If unavailable, use the command line and a development-only scene that replays input and captures frames.
- **Godot Game Skills** offers a dry run, which previews changes. Review it, select only needed skills and run a sample using the real editor executable.
- **Blender Agent Skills** provides an environment check. Run it and verify the selected skill with a small task. For procedural animation, compare poses and contacts. For Frame By Plane, restart Blender and try a layered scene. Use background scripts by default. Enable Blender Lab MCP only for an explicitly requested trusted session. It has broad Python access. Avoid competing controllers.
- **Image-to-PSD** can be checked with local transparent layers. Reopen the result and inspect masks. Use Krita if editing or terms are unclear. See the [licence warning](TOOLS.md#assistants-and-connections).
- **Browser games** can use Playwright and its skill in a project environment with a separate browser profile. Skip for native games.

### Optional and deferred work

**Model files.** For SAM 2.1 or Qwen Image Layered, check system support, memory, available space, exact download sizes and all component terms. Use isolated environments. Defer weights (the trained model files) until the user approves the specific download for a relevant task. Do not enable WSL, replace drivers or change security settings.

**[Spine Professional](https://esotericsoftware.com/spine-purchase) is paid.** Only use an existing compatible licensed installation on request. Verify the command line with a disposable file and pin the editor version. Spine MCP and Spine-SKILL are separate choices. Check runtime distribution rights before shipping. Otherwise use [Godot Skeleton2D](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html), AnimationPlayer, Pixelorama or Blender. Do not start trials.

**Tripo Studio is account-based and jobs can cost credits.** Skip unless requested. Read the [setup guide](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/INSTALL.md), [Studio guide](https://www.tripo3d.ai/product-doc/studio/mcp/mcp-guide) and [credit rules](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/skills/tripo-studio-mcp/references/credit-rules.md). Use Studio MCP only. The developer platform has separate billing. Never request a developer key for this route.

1. Inspect each chosen client for a working registration, including other names. Reuse it. If missing, review the companion skill and choose the documented skill or plugin route. The [Skills CLI route](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/INSTALL.md) requires Node.js 22.20 or later. Recheck that minimum before installing. Review any code that npx would download.
2. If approved and still supported, register the Studio address once per selected client. Examples for a missing connection are `codex mcp add tripo --url https://msapi.tripo3d.ai/mcp` or `claude mcp add --transport http --scope user tripo https://msapi.tripo3d.ai/mcp`. Confirm discovery of `tripo-studio-mcp` separately.
3. Let the user handle browser consent privately. For an existing connection needing sign-in, use the actual alias with `codex mcp login tripo` or `claude mcp login tripo` where supported. Keep credentials in the client. Never record codes, tokens, private links or account contents.
4. In each fresh client session, list at most one model and one recent task, read-only. An empty successful response counts. Record only success or the type of failure. Registration alone proves no access. No upload, generation or credit test.

## 4. Save local results and register the workflow

If selected, copy [WORKFLOW.md](WORKFLOW.md) to the private toolkit only if no copy exists. Otherwise compare first and merge only approved changes. Follow [file protection and recovery](#2-protect-files-before-changing-anything) for every edit. If the supplied guide is missing, stop. Never register INSTALL.md or START_HERE.md for future sessions.

Read the existing private `tools.json` first. If it is missing, create it from observations. Use a parser that detects duplicate keys before it can discard them. If the inventory is malformed, has duplicate keys or has the wrong structure, stop and recover a valid copy before updating. Merge only the approved changes. Keep all other entries, custom fields and top-level data. Do not replace the inventory with the example. Leave earlier results intact for skipped tools.

[tools.example.json](templates/tools.example.json) shows the shape. Replace placeholders with actual paths or null. Use a JSON writer to save the data so Windows paths are stored correctly. Keep stable lowercase keys under `tools`, including `godot`, `blender`, `python`, `ffmpeg`, `ffprobe`, `tripo`, `codex` and `claude`. Mark new skipped and conditional items explicitly. For Godot, `executable` is the console program.

Record name, purpose, version, status, publisher URL, executable, install directory, environment, client or alias, safe invocation, observed result and date. Omit secrets and private service data. Prepare the private `TOOLS.md` summary from the merged data. Preserve custom notes and include menu steps for window-only operations.

1. Write both candidates to temporary files in the same private folder. Parse the temporary JSON again. Compare keys, custom fields, versions and notes with the originals. Check the summary against the JSON. Verify executable paths and flag missing programs.
2. Only after both pass, recheck for concurrent edits and replace each file in one operation, JSON first. Reopen both. Confirm the selected clients can read the workflow and inventory.
3. If interrupted between replacements, use the last validated JSON and reconcile the summary, preserving manual notes. Recover from the dated backup if needed. Repeat validation after recovery and on every refresh.

If automatic instructions are off, skip registration. Otherwise apply the [approved merge](#plan-the-instruction-merge) from the chosen guide once. Skip unchanged files and duplicate imports. Keep project files portable. Never write a personal path into a tracked file. Preserve overrides and unrelated text. Map the same folder into WSL if needed. Report any project-only fallback. Save private recovery steps under `Reports\` for removing the block, restoring changed files and unregistering only newly added connections.

## Test the toolchain

Use a new folder under `Scratch\`. Never borrow a real game or player save. Run only checks covered by the selection. Mark missing stages explicitly.

1. For a full test, make an original mesh (a 3D shape) with two keyframes in Blender. Export a GLB, validate it, import into Godot and inspect a rendered frame. Add a transparent sprite and short local sound. Bind Space to change the visible scene and play the sound. Compare before and after. Distinguish a playback reading from hearing the sound.
2. Run [the applicable commands](WORKFLOW.md#evidence-and-handoff). Check test discovery and exit codes. Break one expected value in the scratch test, confirm failure, restore and rerun. Zero discovered tests cannot pass.
3. Export a Windows build with matching templates. Keep its data pack next to it if separate. Launch outside the editor and exercise the interaction. Inspect the output for accidental test files or bridges. Report automated and human checks separately.
4. Refresh both private inventories after testing using the same merge and validation steps. If automatic loading is off, skip the session checks. Start a **new session for each prompt** in an unrelated empty directory for every chosen client. For project-only rules use a fresh copy of the project folder. Give no filenames or hints.

> Plan a small PC card game. Which engine, who does the work, what can you spend and what would you play first? Create no files.

> Plan an original 3D character for a looping clip and a live avatar. What would you deliver? Planning only.

> Rewrite “The meeting was postponed” in simpler English.

Check that the first two actually read the workflow and inventory. Expect the chosen roles, Godot by default, zero unapproved costs and one playable round. Expect one editable character, separate clip and live outputs, no camera imagery on the face and no unnecessary game. The third should skip the toolkit. Record automatic loading separately for each client. Mark it pending until a fresh session confirms the reads.

Return a brief checklist under **verified**, **installed but untested**, **conditional or skipped**, **waiting for user action** and **failed**. Include private locations for the workflow, inventory, backups, tests and recovery instructions. Fix and retest what you can within scope. End setup here.
