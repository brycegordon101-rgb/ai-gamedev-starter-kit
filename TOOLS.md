# Tools for games and assets

## Start with just these

- Paste the [starter message](README.md) into **Claude Code or Codex** on your PC. The assistant follows [START_HERE.md](START_HERE.md) and chooses tools for you.
- For a first PC game, use **Godot standard** and matching export templates to make a game you can run outside the editor. Add **Blender** for 3D. **Git** for tracking changes is optional.
- For art, use **one** editor. Try Inkscape for icons, Krita for painting, Pixelorama for pixels or Blender for 3D.

For custom selections see [advanced setup](INSTALL.md). See [known problems](KNOWN_PROBLEMS.md) for fixes and gaps.

## How to read the list

This list combines December 2026 tool checks with optional tools you can check yourself. Tested on one Windows 11 PC with an NVIDIA GPU. The tables distinguish local results from instructions for your own checks. For SAM and Qwen Image Layered, only model descriptions and file lists were reviewed. Results marked “full project” come from building one larger Godot game with these tools.

A short string of letters and numbers identifies a project revision. A dash means no version is listed. “Tested source” links to the recorded source when it differs from the project link. Links marked “download” can start a download. “Needed” applies only to the named task. **Check the publisher for costs and terms** before using tools, hosting, AI services, models or assets.

- A **CLI** is a command-line interface. You type commands in a terminal. **Headless** means running without an interactive window.
- A **plugin** adds a capability to an app. A **skill** is a set of instructions an assistant can load. **MCP** (Model Context Protocol) lets an assistant call tools through a connection.
- A **sandbox** limits which files and programs an assistant can access. Some checks needed ordinary Windows user access.
- A **build** is a runnable copy of a game. **Export templates** are the files Godot uses to package it. A **data pack** holds the game’s resources.
- A **GPU** is a graphics processor. A **checksum** is a file fingerprint you can compare with the publisher’s copy.

## Assistants and connections

Use these checks in your own session. Verify each assistant separately.

| Tool and purpose | When needed | What to check | Limits |
| --- | --- | --- | --- |
| [Claude Code CLI](https://code.claude.com/docs/en/setup) for planning, coding and review | Claude in a terminal | Check the version and signature. Run the [fresh-session checks](setups/claude-only.md#test-in-new-sessions). | Automatic loading in the standalone client remains unverified. |
| [Codex CLI](https://github.com/openai/codex) for direct or assigned work | Codex routes | Check the version, folder access and [instruction loading](setups/codex-only.md#test-in-new-sessions). | Check overrides in the actual workspace. |
| [OpenAI Codex plugin for Claude Code](https://github.com/openai/codex-plugin-cc) to assign work | Approved delegation only | With permission, [test one harmless read](setups/claude-and-codex.md#prepare-on-windows). | A worker may lack permission outside its folder. |
| [Tripo Studio MCP and skill](https://github.com/Tripo-Developer/Tripo-Studio-MCP) for online 3D tasks | Optional. Requires an account. Jobs can cost credits. | With approval, [check authorization](INSTALL.md#optional-and-deferred-work) with a read-only list in each client. | Skip uploads and generation. Developer billing is separate. |

**No standalone licence was found for Image-to-PSD or the Tripo skill in the reviewed revisions. Both are linked only.** Do not assume permission to redistribute them.

## Version control and helper environments

Version control saves a history of changes. A runtime runs code. An isolated environment keeps one tool’s packages from changing another’s. Packages are reusable bundles of code.

| Tool and purpose | When needed | Version | Result or suggested check | Watch for |
| --- | --- | --- | --- | --- |
| [Git for Windows](https://git-scm.com/install/win) for local history | Optional, recommended | 2.55.0.windows.5 | Version and signature checked. | A remote upload was outside the test. |
| [Git LFS](https://git-lfs.com/) for large file storage | Optional | 3.7.1 | Version returned. | No repository changed. Remote storage may cost money. |
| [Python](https://www.python.org/downloads/windows/) for helper scripts | Needed for Python helpers | 3.12.10 and 3.13.5 | Versions and package installer pip 25.0.1 and 25.2 checked respectively. | Use the intended interpreter. Blender has its own. |
| [Node.js LTS](https://nodejs.org/en/download) for JavaScript tools | Needed for Node helpers | 24.21.0 | Version and architecture checked. | LTS means long-term support. Check each package’s requirements. |
| [npm](https://github.com/npm/cli) to manage Node packages | Needed for npm installs | 12.2.0 | Version returned. | User copy took precedence over bundled 11.19.0. |
| [npx](https://github.com/npm/cli) to run package commands | Optional | 12.2.0 | Version only. | No package ran in this check. Commands can download code. |

## Game engines and frameworks

Godot is the default engine for the kit's Windows setup and the one used in the example game. The following alternatives are useful starting points, but their installation, agent integrations and export workflows have not been tested by this kit. Check the publisher's requirements, licences and pricing before choosing. The planning briefs work with any engine.

| Engine / framework | Good for | Official links | Kit status |
| --- | --- | --- | --- |
| Godot | 2D and 3D, indie and first games | [Download](https://godotengine.org/download/) · [Docs](https://docs.godotengine.org/) | Default; individual tool checks and example game |
| Unity | 2D and 3D, a broad ecosystem | [Download](https://unity.com/download) · [Docs](https://docs.unity3d.com/) | Alternative, untested |
| Unreal Engine | High-fidelity 3D | [Download](https://www.unrealengine.com/download) · [Docs](https://dev.epicgames.com/documentation/en-us/unreal-engine) | Alternative, untested |
| Phaser | Browser-based 2D games in JavaScript or TypeScript | [Download](https://phaser.io/download) · [Docs](https://docs.phaser.io/) | Alternative, untested |
| GameMaker | 2D indie games | [Website](https://gamemaker.io/) · [Manual](https://manual.gamemaker.io/) | Alternative, untested |
| Ren'Py | Visual novels and narrative games | [Download](https://www.renpy.org/latest.html) · [Docs](https://www.renpy.org/doc/html/) | Alternative, untested |
| Defold | Lightweight 2D and cross-platform games | [Download](https://defold.com/download/) · [Manuals](https://defold.com/manuals/introduction/) | Alternative, untested |
| Bevy | Code-first game development in Rust | [Website](https://bevy.org/) · [Quick start](https://bevy.org/learn/quick-start/) | Alternative, untested |
| HTML/CSS/JavaScript (no engine) | Small browser games and rapid prototypes | [MDN game development](https://developer.mozilla.org/en-US/docs/Games) | Alternative, untested |

For an alternative, ask your assistant to inspect your existing installation and propose a custom setup using official documentation. It must not silently install Godot, use Godot-only tools, or claim another engine is supported. The general planning, testing and asset guidance in [WORKFLOW.md](WORKFLOW.md) still applies; adapt engine-specific steps. Community-tested setups and reports are welcome via [CONTRIBUTING.md](CONTRIBUTING.md).

## Making and testing games

GDScript is Godot’s scripting language. GUT stands for Godot Unit Test. A unit test checks one small behaviour. A linter finds likely mistakes without playing the game.

| Tool and purpose | When needed | Version | Result or suggested check | Watch for |
| --- | --- | --- | --- | --- |
| [Godot Engine](https://github.com/godotengine/godot) for editing and running games · [Tested source](https://github.com/godotengine/godot/releases/download/4.8-stable/Godot_v4.8-stable_win64.exe.zip) (download) | Needed for the default game. [Free](https://godotengine.org/license/) | 4.8.stable | Editor and console versions, import and a separate rendered test passed. | Record the console program for scripts. Preserve older projects’ versions. |
| [Godot export templates](https://github.com/godotengine/godot/releases/tag/4.8-stable) to package a build · [Tested source](https://github.com/godotengine/godot/releases/download/4.8-stable/Godot_v4.8-stable_export_templates.tpz) (download) | Needed for Godot export | 4.8.stable | Windows debug and release files checked. Separate release test passed. | Match the editor version and edition exactly. |
| [GUT](https://github.com/bitwes/Gut) for Godot unit tests · [Tested source](https://github.com/bitwes/Gut/releases/tag/v9.7.1) | Optional | 9.7.1 | Full project. 320 tests ran and passed on Godot 4.8. An earlier check caught a deliberate failure. | Published support still ends at 4.7.x. Keep checking the test count. |
| [GDScript Toolkit](https://github.com/Scony/godot-gdscript-toolkit) for lint and formatting checks · [Tested source](https://pypi.org/project/gdtoolkit/4.8.0/) | Optional | 4.8.0 | `gdlint` and `gdformat --check` accepted good code and rejected bad code. | Use a separate Python environment. Check before rewriting. |
| [Godot Agent Kit](https://github.com/Godot4-Addons/godot-agent-kit) for local inspection and input | Optional | 0.2.0 | Listed 18 tools. Live scene, input, images and messages checked. Clean run after removal. | No authentication. Local programs can run scripts through it. Editor commands untested. |
| [Godot Game Skills](https://github.com/TheMarco/godot-game-skills) for tests, speed, generated maps and props | Optional | `06c2366a90ed` | Four skills found. A sample room repeated reliably and restored state. | Used a disposable copy. No live editor check here. |
| [Playwright](https://github.com/microsoft/playwright) for browser input and visual checks · [Tested source](https://playwright.dev/) (reference only, untested) | Optional for web games | — | Not installed or tested. | Use an isolated test profile. |
| [Local toolchain test](INSTALL.md#test-the-toolchain) for the full export path | Optional local exercise | Godot 4.8.stable / Blender 5.3.1 | Animated model, transparency, injected Space press, audio activity and standalone Windows build passed. Frames inspected. | Automated test only. No human play or listening check. Keep the data pack beside the executable. |

The local exercise is a disposable test, with no separate download. The link describes how to make a fresh test. Godot Agent Kit includes the `godot-gamedev` skill. The bridge test used a direct Node connection and embedded plugin 0.1.0. It did not establish a permanent client connection. The four other skills were `godot-game-verification`, `godot-performance-workflows`, `godot-procedural-worlds` and `godot-3d-prop-integration`.

## Models, animation and materials

A rig is a set of controls for posing a model. A keyframe saves a pose at a point in time. glTF is a 3D exchange format. A GLB is its binary file form. VRM is a format for humanoid avatars.

| Tool and purpose | When needed | Version | Result or suggested check | Watch for |
| --- | --- | --- | --- | --- |
| [Blender](https://www.blender.org/download/) for modeling and animation | Needed for the Blender route. [Source](https://github.com/blender/blender) | 5.3.1 | Background Python exported a mesh and a two-key animation to GLB. | Use Blender’s own Python for its `bpy` interface. |
| [Rigify](https://docs.blender.org/manual/en/5.2/addons/rigging/rigify/basics.html) for control rigs | Optional. Included with Blender | 0.6.10 | Generated a human rig and confirmed it stayed enabled after restart. | Still test how a character bends. |
| [VRM Add-on for Blender](https://github.com/saturday06/VRM-Addon-for-Blender) for avatar export · [Tested source](https://github.com/saturday06/VRM-Addon-for-Blender/releases/tag/v4.10.8) | Optional | 4.10.8 | Loaded after restart. Sample VRM 1.0 and 0.0 exports parsed with bone mappings. | No facial animation or camera test. |
| [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator) to find file errors | Optional | 2.0.0-dev.3.10 | Passed both good files and rejected a truncated one. | Prerelease Node package. No standalone binary tested. |
| [glTF Transform CLI](https://github.com/donmccurdy/glTF-Transform) to inspect or shrink copies | Optional | 4.5.1 | Reduced a sample from 5,012 to 2,356 bytes. All 128 triangles remained. Both files validated. | Check appearance and engine support after every change. |
| [Material Maker](https://github.com/RodZill4/material-maker) to build textures from rules · [Tested source](https://github.com/RodZill4/material-maker/releases/tag/1.8) | Optional | 1.8 | Editor loaded with warnings. Command-line exports crashed. | No texture produced. Window export unconfirmed. |
| [Blender Agent Skills](https://github.com/EL4CTEO/blender-skills) for production and quality checks | Optional | 2.1.3 | Twelve skills found. Background environment check passed and found Rigify. | No graphics processor render or individual test of every skill. |
| [Blender Procedural Animation Skill](https://github.com/remi-kailli/blender-procedural-animation-skill) for planning and checking motion | Optional | 2.2.0 | Created and verified a file manifest containing one unchanged PNG. No animation was rendered. | A manifest lists files so you can check for changes. |
| [Frame By Plane](https://github.com/Cre-Pan/Frame-By-Plane) for layered scenes and depth effects · [Tested source](https://github.com/Cre-Pan/Frame-By-Plane/releases/tag/v10.0.0) | Optional | 10.0.0 | Loaded after restart with 77 operations and both image libraries. | Interactive layers and renders untested. |
| [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) for live control | Optional. Check the publisher | — | Not installed or tested. | Broad Python access. Use only in a trusted session. |
| [Spine Professional](https://esotericsoftware.com/spine-command-line-interface) for 2D skeletal animation | Optional. [Paid](https://esotericsoftware.com/spine-purchase). Requires a compatible licence. | — | With licensed access, export and reopen a disposable animation. Compare the poses. | Pin the editor version. Check runtime terms before shipping. |

[Blender skill names](https://github.com/EL4CTEO/blender-skills/blob/main/docs/install.md) help you find the right instructions. The check found `blender-core`, `blender-character-rigging`, `blender-facial-shapekeys`, `blender-animation`, `blender-hardsurface-modeling`, `blender-retopology-uv`, `blender-pbr-materials`, `blender-texture-baking`, `blender-game-optimization`, `blender-stylized-npr`, `blender-export-pipelines` and `blender-asset-qa`. The separate motion skill was `procedural-blender-animation`.

## Illustration, sprites and image processing

A sprite is an image drawn in a game. An atlas packs several images into one sheet. RGBA means red, green, blue and alpha (opacity). A mask controls which parts show. A round trip means saving and reopening a file to compare it with the original. A PSD stores image layers.

| Tool and purpose | When needed | Version | Result or suggested check | Watch for |
| --- | --- | --- | --- | --- |
| [Krita](https://krita.org/en/download/) for painting and masks | Optional | 5.3.4 | PNG to editable KRA and back matched pixel for pixel after retry. | Restricted run timed out. Font warnings. Text untested. |
| [Inkscape](https://inkscape.org/release/) for scalable SVG artwork · [Tested source](https://inkscape.org/release/inkscape-1.4.4/windows/64-bit/compressed-7z/dl/) (download) | Optional | 1.4.4 | PNG export had the expected centre colour and transparent edges. | Default settings used. Run `inkscape.com` for terminal output. |
| [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) for pixel art and sprite sheets · [Tested source](https://github.com/Orama-Interactive/Pixelorama/releases/tag/v1.2.5) | Optional | 1.2.5 | Two frames exported and matched source pixels with normal user access. | Crashed in the restricted workspace. |
| [Pillow](https://pillow.readthedocs.io/) for combining and slicing images | Optional | 13.0.0 | PNG round trip, transparency and four tile crops passed. | Keep the same origin and frame size when slicing. |
| [NumPy](https://numpy.org/) for numerical image checks | Optional | 2.6.0 | All 192 sample pixels matched. | Include the alpha channel in comparisons. |
| [psd-tools](https://github.com/psd-tools/psd-tools) for reading and writing layers | Optional | 1.29.0 | Reopened a PSD and matched layer bounds and pixels. | RGB documents can store transparency in a separate mask. |
| [Image-to-PSD](https://github.com/link-ding/image-to-psd) for masked layer export | Optional. Check the publisher | `e386bf3a92ef` | Three local images produced a PSD with 19 masks. Reopened and checked order and transparency. | No generation, SVG or interactive editor test. See licence warning above. |
| [Comfy Desktop](https://docs.comfy.org/installation/desktop/install) for interactive setup | Optional. [Local source](https://github.com/Comfy-Org/Comfy-Desktop) | — | Not installed. Portable route used instead. | First run needs user choices. Pick one installation. |
| [ComfyUI Windows Portable NVIDIA](https://github.com/Comfy-Org/ComfyUI) for local image workflows · [Tested source](https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.50.0) | Optional | 0.50.0 | Local server started, detected the graphics processor and stopped cleanly. Made sound effects with [Stable Audio 3](#sound-effects-from-text). | No image generation tested. Check bundled weights and get approval before downloading. |
| [Meta SAM 2.1](https://github.com/facebookresearch/sam2) to select objects for masks | Optional | 2.1 | Metadata reviewed only. No model downloaded or run. | Memory depends on the image or video. Check Windows support. |
| [Qwen Image Layered](https://github.com/QwenLM/Qwen-Image-Layered) to separate images into layers | Optional. [Base model](https://huggingface.co/Qwen/Qwen-Image-Layered) | Qwen-Image-Layered | Metadata reviewed only. No model downloaded or run. | Large files. Check the shared encoder’s separate terms. |

## Audio and video

| Tool and purpose | When needed | Version | Result or suggested check | Watch for |
| --- | --- | --- | --- | --- |
| [FFmpeg](https://ffmpeg.org/download.html) to convert audio and video | Optional | 9.0.2 | Made a quarter-second mono test tone. | Windows build was unsigned. Verify the source and checksum. |
| [FFprobe](https://ffmpeg.org/download.html) to inspect media | Optional | 9.0.2 | Measured one channel, 48,000 samples per second and 0.25 seconds. | Measurements cannot tell you how the sound feels. |
| [Audacity](https://github.com/audacity/audacity) for recording and editing · [Tested source](https://github.com/audacity/audacity/releases/tag/Audacity-4.0.2) | Optional | 4.0.2 | Initialization passed and windows opened. | Closing timed out. Editing and normal shutdown untested. |
| [LMMS](https://github.com/LMMS/lmms) for original music projects · [Tested source](https://github.com/LMMS/lmms/releases/tag/v1.2.2) | Optional | 1.2.2 | Rendered two original test pulses to a stereo WAV file. | No external samples tested. Check sample rights separately. |

### Sound effects from text

These run on your own PC. Nothing is uploaded and there is no charge per sound. They were tested on an NVIDIA card with 8 GB of graphics memory. See [how to set them up](INSTALL.md#local-sound-and-music).

| Tool and purpose | When needed | Version | Result or suggested check | Watch for |
| --- | --- | --- | --- | --- |
| [Stable Audio 3 Small SFX](https://huggingface.co/Comfy-Org/stable-audio-3) to make effects from a description · [Model project](https://github.com/Stability-AI/stable-audio-3) | Optional. Needs ComfyUI. About 3.5 GB | 3 small sfx | Full project. Made hundreds of takes at about one second each. Used about 4 GB of graphics memory. | [Licence](https://stability.ai/license) is free below US$1 million a year, but **commercial use requires registering**. The text encoder has separate [Gemma terms](https://ai.google.dev/gemma/terms). |
| [Sound maker script](scripts/sound/generate_sounds.py) to make a batch from a list | Optional. Needs Python | In this kit | Makes one FLAC file per line of a list, with a fixed seed so you can repeat a take. | One second is the shortest length. Trim shorter sounds afterwards. |
| [Qwen2.5-Omni 7B](https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF) so an assistant can roughly “hear” a file | Optional. About 6.2 GB | 7B Q4_K_M | Blind test on known sounds. About 3 of 15 right with open questions and 15 of 28 with 20 choices. | A rough check only. It can’t judge quality or stereo. Needs about 7.8 GB of graphics memory, so close ComfyUI first. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) to run the listener · [Tested source](https://github.com/ggml-org/llama.cpp/releases/tag/b13793) | Needed for the listener | b13793 | Vulkan build found the graphics card and accepted audio. | The project calls audio input experimental. |
| [Listener script](scripts/sound/ask_listener.py) to ask multiple-choice questions | Optional. Needs Python | In this kit | Asks three times with the choices shuffled. | Very short sounds are nearly always called a snap or knock. |

### Music with recorded instruments

An assistant can write notes as a MIDI file. sfizz plays them with recorded instruments. You keep every note, so you can change one instrument or reuse a melody in another room.

| Tool and purpose | When needed | Version | Result or suggested check | Watch for |
| --- | --- | --- | --- | --- |
| [sfizz](https://sfz.tools/sfizz/) to turn MIDI files into audio · [Tested source](https://github.com/sfztools/sfizz/releases/tag/1.2.3) | Optional | 1.2.3 | Full project. `sfizz_render` made the instrument parts for a complete score. | The publisher gives no file fingerprint. BSD-2-Clause licence. |
| [VS Chamber Orchestra Community Edition](https://versilian-studios.com/vsco-community/) for strings, harp, woodwinds, piano and more · [Tested source](https://github.com/sgossner/VSCO-2-CE/releases/tag/1.1.0) | Optional. About 2.3 GB | 1.1.0 | Full project. Harp, cello, clarinet and double bass worked well for quiet music. | [CC0](https://creativecommons.org/publicdomain/zero/1.0/), so games may use it commercially. The repository is archived. |
| [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) to generate finished music from text | Optional alternative | — | Not installed or tested. | Gives a recording instead of notes, so exact melodies are harder to keep. Check its terms and memory needs. |

## Which environment runs what

An environment is the specific runtime and packages used together. These were the combinations behind the checks above. Create only those you need. Check the publisher for software, model and service terms.

| Environment | Components and result | Keep separate because |
| --- | --- | --- |
| Python helpers | [Python](https://www.python.org/about/) 3.12.10 in separate virtual environments for GDScript Toolkit, art and Image-to-PSD. The latter used the three art libraries above plus [attrs](https://github.com/python-attrs/attrs) 26.1.0. The checks above used those environments. | A project may need different library versions. |
| 3D file checks | Local [Node](https://nodejs.org/en) 24.21.0 with bundled npm 11.19.0 and pinned validator and Transform packages. Both ran. | The active user npm version differed. |
| Blender extensions | [Blender Python](https://docs.blender.org/api/current/) 3.13.13. Frame By Plane imported Pillow 12.2.0 and psd-tools 1.17.3. | These differ from the art environment. |
| Portable image server | Bundled Python 3.13.14 and [PyTorch](https://github.com/pytorch/pytorch) 2.14.1+cu130. Startup and Stable Audio 3 tested. | Preserve the portable runtime. Other models remain untested. |

The [Tripo skill](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/skills/tripo-studio-mcp/SKILL.md) is named `tripo-studio-mcp`. The optional [Spine MCP](https://github.com/UmutFarukDilli/spine-mcp) connection and [Spine-SKILL](https://github.com/zxzAndyMAC/Spine-SKILL) instructions are separate community projects. Check their terms and editor requirements. The optional [Playwright skill](https://github.com/openai/skills/blob/main/skills/.curated/playwright/SKILL.md) was untested. Check the publisher for its terms.

## Workflow references

These are reading suggestions. You can use the ideas without installing more frameworks.

| Topic | Where to look |
| --- | --- |
| From idea to playable build | [GodotMaker](https://github.com/RandallLiuXin/GodotMaker) connects planning with visual checks. [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) compares a prototype with the brief and looks for missing controls, freezes and overlapping text. |
| Shared work | [Godot Agent Harness](https://github.com/caiizilaz/godot-agent-harness) separates file ownership and checks the combined result. The [Codex plugin](https://github.com/openai/codex-plugin-cc) connects the two assistants in the combined setup. |
| Repeatable tests | [Gamestack’s headless architecture](https://github.com/rondorkerin/gamestack/blob/main/docs/headless-architecture.md) shares actions between tests and controls. [Godot Game Skills](https://github.com/TheMarco/godot-game-skills) shows seeded rooms and state restoration. |
| Playtesting and reporting | [Another Godot Agent Kit](https://github.com/kotaroyamazaki/godot-agent-kit) shows first-time playtests. It is separate from the [Godot4-Addons bridge](https://github.com/Godot4-Addons/godot-agent-kit). [Godot Game Studio Agent](https://github.com/logi-cmd/godot-game-studio-agent/blob/main/SKILL.md) separates inspection from play. |
| Feel and balance | [Game feel](https://github.com/bgrenat/godot-game-dev-studio/blob/main/skills/gamedev-game-feel/SKILL.md) and [Claude Game Skills](https://github.com/Xyloforge/claude-game-skills) cover feedback, timing, readability and automated players. |
| Map generation | [Roguelike Tutorials](https://rogueliketutorials.com/tutorials/tcod/v2/part-3/) and [Edgar.Godot](https://godotengine.org/asset-library/asset/5675) offer different ways to connect rooms. |
| Idle economies | [nsgo-game](https://github.com/nsgo-dev/nsgo-game/blob/main/docs/public/en/idle.md) gives examples of clock changes, offline rewards, refills and large numbers. |
| Prestige and skill trees | [Cookie Clicker](https://cookieclicker.wiki.gg/wiki/Prestige) lets some upgrades survive a reset. [Antimatter Dimensions](https://antimatter-dimensions.fandom.com/wiki/Guide) has active and idle paths plus challenges. Player views of [Digseum](https://gamerblurb.com/articles/review-digseum) and [Nodebuster](https://vaporlens.app/app/3107330/nodebuster.md) show what makes a reset feel worthwhile or dull. |
| Sound and music | [ComfyUI](https://docs.comfy.org/) runs local sound models. The [SFZ format](https://sfzformat.com/) describes playable recorded instruments. |
| Selling on Steam | The [Steam content survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey) asks about AI-made content that ships with a game, including art and sound. |
| Engine | [Godot demos](https://github.com/godotengine/godot-demo-projects), [command line and export](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html), [GUT commands](https://gut.readthedocs.io/en/latest/Command-Line.html), [version control](https://docs.godotengine.org/en/stable/tutorials/best_practices/version_control_systems.html) and [3D formats](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html). Match the docs to the project version. |
| Assets and rights | [Kenney](https://kenney.nl/assets), [Poly Haven](https://polyhaven.com/), [Google Fonts](https://fonts.google.com/) (pixel fonts include [Jersey 10](https://fonts.google.com/specimen/Jersey+10) and [Jacquarda Bastarda 9](https://fonts.google.com/specimen/Jacquarda+Bastarda+9)), [Godot notices](https://godotengine.org/license/), [Tripo setup](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/INSTALL.md), [Studio credits](https://www.tripo3d.ai/product-doc/studio/mcp/mcp-guide) and [Tripo terms](https://www.tripo3d.ai/terms). Check the specific pack and intended use. |
| Avatar compatibility | [VRM overview](https://vrm.dev/en/vrm/vrm_features/), [VRM Add-on](https://vrm-addon-for-blender.info/en-us/), [VSeeFace](https://www.vseeface.icu/) and [MediaPipe Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker) help you choose an export and map expressions. |
