# Tools for games and assets

## Start with just these

- Choose **Claude Code or Codex** using [one setup](README.md#choose-your-setup). Only the combined setup needs the plugin.
- For a first PC game, use **Godot standard**. Add its matching export templates to make a game you can run outside the editor. **Git** helps you undo changes.
- For art, pick **one** editor. Try Krita for painting, Pixelorama for pixels or Blender for 3D. An asset on its own may need no game engine.

Read [INSTALL.md](INSTALL.md) before making changes. See [known problems](KNOWN_PROBLEMS.md) for fixes and gaps.

## How to read the list

These 44 entries describe checks from December 2026. Tested on one Windows 11 PC with an NVIDIA GPU. The version column shows what was checked. For SAM and Qwen, only the model descriptions and file lists were reviewed. A short string of letters and numbers can identify a specific revision of a project. A dash means no version tested. “Tested source” links to the recorded source when it differs from the project link. The result column says exactly what ran. Links marked “download” can start a download. “Needed” applies only to the named task. “Free” refers to local software or source available from the linked project. Hosting, AI use, model files and assets can have separate terms. Check the publisher before use.

- A **CLI** is a command-line interface. You type commands in a terminal. **Headless** means running without an interactive window.
- A **plugin** adds a capability to an app. A **skill** is a set of instructions an assistant can load. **MCP** (Model Context Protocol) lets an assistant call tools through a connection.
- A **sandbox** limits which files and programs an assistant can access. Some checks needed ordinary Windows user access.
- A **build** is a runnable copy of a game. **Export templates** are the files Godot uses to package it. A **data pack** holds the game’s resources.
- A **GPU** is a graphics processor. A **checksum** is a file fingerprint you can compare with the publisher’s copy.

## Assistants and connections

| Tool and purpose | Need and cost | Version | What worked | Watch for |
| --- | --- | --- | --- | --- |
| [Claude Code CLI](https://code.claude.com/docs/en/setup) for planning, coding and review | Needed for Claude in a terminal. Check the publisher for access costs | 2.1.289 | Version and signature checked. Desktop instructions loaded in the two relevant sessions and stayed out of an unrelated one. | Standalone CLI automatic loading was untested. Check each client separately. |
| [Codex CLI](https://github.com/openai/codex) for direct or assigned work | Needed for the Codex routes. Free client, check the publisher for usage costs | 0.169.0 | Version checked. Local read and three instruction checks passed. | Check home-folder access from the actual workspace. |
| [OpenAI Codex plugin for Claude Code](https://github.com/openai/codex-plugin-cc) to assign work | Needed for combined route. Free plugin, separate AI access | 1.0.6 | Version matched. A delegated local read succeeded. | A delegated worker could not approve access outside the workspace. |
| [Tripo Studio MCP and skill](https://github.com/Tripo-Developer/Tripo-Studio-MCP) for online 3D tasks | Optional. Account and possible paid credits. Check the publisher for skill terms | 0.1.17 | Read-only connection verified in one client. | Check authorization separately in each client. No upload or generation tested. Developer billing is separate. |

**No standalone licence was found for Image-to-PSD or the Tripo skill in the reviewed revisions. Both are linked only.** Do not assume permission to redistribute them.

## Version control and helper environments

Version control saves a history of changes. A runtime runs code. An isolated environment keeps one tool’s packages from changing another’s. Packages are reusable bundles of code.

| Tool and purpose | Need and cost | Version | What worked | Watch for |
| --- | --- | --- | --- | --- |
| [Git for Windows](https://git-scm.com/install/win) for local history | Optional, recommended. Free | 2.55.0.windows.5 | Version and signature checked. | A remote upload was outside the test. |
| [Git LFS](https://git-lfs.com/) for large file storage | Optional. Free client | 3.7.1 | Version returned. | No repository changed. Remote storage may cost money. |
| [Python](https://www.python.org/downloads/windows/) for helper scripts | Needed for Python helpers. Free | 3.12.10 and 3.13.5 | Versions and package installer pip 25.0.1 and 25.2 checked respectively. | Use the intended interpreter. Blender has its own. |
| [Node.js LTS](https://nodejs.org/en/download) for JavaScript tools | Needed for Node helpers. Free | 24.21.0 | Version and architecture checked. | LTS means long-term support. Check each package’s requirements. |
| [npm](https://github.com/npm/cli) to manage Node packages | Needed for npm installs. Free CLI | 12.2.0 | Version returned. | User copy took precedence over bundled 11.19.0. |
| [npx](https://github.com/npm/cli) to run package commands | Optional. Free CLI | 12.2.0 | Version only. | No package ran in this check. Commands can download code. |

## Making and testing games

GDScript is Godot’s scripting language. GUT stands for Godot Unit Test. A unit test checks one small behaviour. A linter finds likely mistakes without playing the game.

| Tool and purpose | Need and cost | Version | What worked | Watch for |
| --- | --- | --- | --- | --- |
| [Godot Engine](https://github.com/godotengine/godot) for editing and running games · [Tested source](https://github.com/godotengine/godot/releases/download/4.8-stable/Godot_v4.8-stable_win64.exe.zip) (download) | Needed for the default game. [Free](https://godotengine.org/license/) | 4.8.stable | Editor and console versions, import and a separate rendered test passed. | Record the console program for scripts. Preserve older projects’ versions. |
| [Godot export templates](https://github.com/godotengine/godot/releases/tag/4.8-stable) to package a build · [Tested source](https://github.com/godotengine/godot/releases/download/4.8-stable/Godot_v4.8-stable_export_templates.tpz) (download) | Needed for Godot export. Free | 4.8.stable | Windows debug and release files checked. Separate release test passed. | Match the editor version and edition exactly. |
| [GUT](https://github.com/bitwes/Gut) for Godot unit tests · [Tested source](https://github.com/bitwes/Gut/releases/tag/v9.7.1) | Optional. Free | 9.7.1 | Two passed, one deliberately failed, both passed after repair. | Published support ended at 4.7.x. One example passed on 4.8. |
| [GDScript Toolkit](https://github.com/Scony/godot-gdscript-toolkit) for lint and formatting checks · [Tested source](https://pypi.org/project/gdtoolkit/4.8.0/) | Optional. Free | 4.8.0 | `gdlint` and `gdformat --check` accepted good code and rejected bad code. | Use a separate Python environment. Check before rewriting. |
| [Godot Agent Kit](https://github.com/Godot4-Addons/godot-agent-kit) for local inspection and input | Optional. Free | 0.2.0 | Listed 18 tools. Live scene, input, images and messages checked. Clean run after removal. | No authentication. Local programs can run scripts through it. Editor commands untested. |
| [Godot Game Skills](https://github.com/TheMarco/godot-game-skills) for tests, speed, generated maps and props | Optional. Free | `06c2366a90ed` | Four skills found. A sample room repeated reliably and restored state. | Used a disposable copy. No live editor check here. |
| [Playwright](https://github.com/microsoft/playwright) for browser input and visual checks · [Tested source](https://playwright.dev/) (reference only, untested) | Optional for web games. Free | — | Not installed or tested. | Use an isolated test profile. |
| [Prism Relay toolchain test](INSTALL.md#test-the-toolchain) for the full export path | Optional local exercise. No separate purchase | Godot 4.8.stable / Blender 5.3.1 | Animated model, transparency, injected Space press, audio activity and standalone Windows build passed. Frames inspected. | Automated test only. No human play or listening check. Keep the data pack beside the executable. |

The local exercise is a disposable test, with no separate download. The link describes how to make a fresh test. Godot Agent Kit includes the `godot-gamedev` skill. The bridge test used a direct Node connection and embedded plugin 0.1.0. It did not establish a permanent client connection. The four other skills were `godot-game-verification`, `godot-performance-workflows`, `godot-procedural-worlds` and `godot-3d-prop-integration`.

## Models, animation and materials

A rig is a set of controls for posing a model. A keyframe saves a pose at a point in time. glTF is a 3D exchange format. A GLB is its binary file form. VRM is a format for humanoid avatars.

| Tool and purpose | Need and cost | Version | What worked | Watch for |
| --- | --- | --- | --- | --- |
| [Blender](https://www.blender.org/download/) for modeling and animation | Needed for the Blender route. [Free](https://github.com/blender/blender) | 5.3.1 | Background Python exported a mesh and a two-key animation to GLB. | Use Blender’s own Python for its `bpy` interface. |
| [Rigify](https://docs.blender.org/manual/en/5.2/addons/rigging/rigify/basics.html) for control rigs | Optional. Included with Blender | 0.6.10 | Generated a human rig and confirmed it stayed enabled after restart. | Still test how a character bends. |
| [VRM Add-on for Blender](https://github.com/saturday06/VRM-Addon-for-Blender) for avatar export · [Tested source](https://github.com/saturday06/VRM-Addon-for-Blender/releases/tag/v4.10.8) | Optional. Free | 4.10.8 | Loaded after restart. Sample VRM 1.0 and 0.0 exports parsed with bone mappings. | No facial animation or camera test. |
| [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator) to find file errors | Optional. Free | 2.0.0-dev.3.10 | Passed both good files and rejected a truncated one. | Prerelease Node package. No standalone binary tested. |
| [glTF Transform CLI](https://github.com/donmccurdy/glTF-Transform) to inspect or shrink copies | Optional. Free | 4.5.1 | Reduced a sample from 5,012 to 2,356 bytes. All 128 triangles remained. Both files validated. | Check appearance and engine support after every change. |
| [Material Maker](https://github.com/RodZill4/material-maker) to build textures from rules · [Tested source](https://github.com/RodZill4/material-maker/releases/tag/1.8) | Optional. Free | 1.8 | Editor loaded with warnings. Command-line exports crashed. | No texture produced. Window export unconfirmed. |
| [Blender Agent Skills](https://github.com/EL4CTEO/blender-skills) for production and quality checks | Optional. Free | 2.1.3 | Twelve skills found. Background environment check passed and found Rigify. | No graphics processor render or individual test of every skill. |
| [Blender Procedural Animation Skill](https://github.com/remi-kailli/blender-procedural-animation-skill) for planning and checking motion | Optional. Free skill | 2.2.0 | Created and verified a file manifest containing one unchanged PNG. No animation was rendered. | A manifest lists files so you can check for changes. |
| [Frame By Plane](https://github.com/Cre-Pan/Frame-By-Plane) for layered scenes and depth effects · [Tested source](https://github.com/Cre-Pan/Frame-By-Plane/releases/tag/v10.0.0) | Optional. Free | 10.0.0 | Loaded after restart with 77 operations and both image libraries. | Interactive layers and renders untested. |
| [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) for live control | Optional. Check the publisher | — | Not installed or tested. | Broad Python access. Use only in a trusted session. |
| [Spine Professional](https://esotericsoftware.com/spine-command-line-interface) for 2D skeletal animation | Optional. [Paid](https://esotericsoftware.com/spine-purchase) | 4.2.43 | Binary export and reimport preserved three rotation keys. Packed image pixels matched the source. | Pin the editor version. Check runtime terms before shipping. |

[Blender skill names](https://github.com/EL4CTEO/blender-skills/blob/main/docs/install.md) help you find the right instructions. The check found `blender-core`, `blender-character-rigging`, `blender-facial-shapekeys`, `blender-animation`, `blender-hardsurface-modeling`, `blender-retopology-uv`, `blender-pbr-materials`, `blender-texture-baking`, `blender-game-optimization`, `blender-stylized-npr`, `blender-export-pipelines` and `blender-asset-qa`. The separate motion skill was `procedural-blender-animation`.

## Illustration, sprites and image processing

A sprite is an image drawn in a game. An atlas packs several images into one sheet. RGBA means red, green, blue and alpha (opacity). A mask controls which parts show. A round trip means saving and reopening a file to compare it with the original. A PSD stores image layers.

| Tool and purpose | Need and cost | Version | What worked | Watch for |
| --- | --- | --- | --- | --- |
| [Krita](https://krita.org/en/download/) for painting and masks | Optional. Free desktop build | 5.3.4 | PNG to editable KRA and back matched pixel for pixel after retry. | Restricted run timed out. Font warnings. Text untested. |
| [Inkscape](https://inkscape.org/release/) for scalable SVG artwork · [Tested source](https://inkscape.org/release/inkscape-1.4.4/windows/64-bit/compressed-7z/dl/) (download) | Optional. Free | 1.4.4 | PNG export had the expected centre colour and transparent edges. | Default settings used. Run `inkscape.com` for terminal output. |
| [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) for pixel art and sprite sheets · [Tested source](https://github.com/Orama-Interactive/Pixelorama/releases/tag/v1.2.5) | Optional. Free release | 1.2.5 | Two frames exported and matched source pixels with normal user access. | Crashed in the restricted workspace. |
| [Pillow](https://pillow.readthedocs.io/) for combining and slicing images | Optional. Free | 13.0.0 | PNG round trip, transparency and four tile crops passed. | Keep the same origin and frame size when slicing. |
| [NumPy](https://numpy.org/) for numerical image checks | Optional. Free | 2.6.0 | All 192 sample pixels matched. | Include the alpha channel in comparisons. |
| [psd-tools](https://github.com/psd-tools/psd-tools) for reading and writing layers | Optional. Free | 1.29.0 | Reopened a PSD and matched layer bounds and pixels. | RGB documents can store transparency in a separate mask. |
| [Image-to-PSD](https://github.com/link-ding/image-to-psd) for masked layer export | Optional. Check the publisher | `e386bf3a92ef` | Three local images produced a PSD with 19 masks. Reopened and checked order and transparency. | No generation, SVG or interactive editor test. See licence warning above. |
| [Comfy Desktop](https://docs.comfy.org/installation/desktop/install) for interactive setup | Optional. [Free local source](https://github.com/Comfy-Org/Comfy-Desktop) | — | Not installed. Portable route used instead. | First run needs user choices. Pick one installation. |
| [ComfyUI Windows Portable NVIDIA](https://github.com/Comfy-Org/ComfyUI) for local image workflows · [Tested source](https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.50.0) | Optional. Free local software | 0.50.0 | Local server started, detected the graphics processor and stopped cleanly. | No generation model or image run tested. Check bundled weights and get approval before downloading. |
| [Meta SAM 2.1](https://github.com/facebookresearch/sam2) to select objects for masks | Optional. Free model files | 2.1 | Metadata reviewed only. No model downloaded or run. | Memory depends on the image or video. Check Windows support. |
| [Qwen Image Layered](https://github.com/QwenLM/Qwen-Image-Layered) to separate images into layers | Optional. Free [base model](https://huggingface.co/Qwen/Qwen-Image-Layered) | Qwen-Image-Layered | Metadata reviewed only. No model downloaded or run. | Large files. Check the shared encoder’s separate terms. |

## Audio and video

| Tool and purpose | Need and cost | Version | What worked | Watch for |
| --- | --- | --- | --- | --- |
| [FFmpeg](https://ffmpeg.org/download.html) to convert audio and video | Optional. Free software | 9.0.2 | Made a quarter-second mono test tone. | Windows build was unsigned. Verify the source and checksum. |
| [FFprobe](https://ffmpeg.org/download.html) to inspect media | Optional. Free with FFmpeg | 9.0.2 | Measured one channel, 48,000 samples per second and 0.25 seconds. | Measurements cannot tell you how the sound feels. |
| [Audacity](https://github.com/audacity/audacity) for recording and editing · [Tested source](https://github.com/audacity/audacity/releases/tag/Audacity-4.0.2) | Optional. Free standalone build | 4.0.2 | Initialization passed and windows opened. | Closing timed out. Editing and normal shutdown untested. |
| [LMMS](https://github.com/LMMS/lmms) for original music projects · [Tested source](https://github.com/LMMS/lmms/releases/tag/v1.2.2) | Optional. Free | 1.2.2 | Rendered two original test pulses to a stereo WAV file. | No external samples tested. Check sample rights separately. |

## Which environment runs what

An environment is the specific runtime and packages used together. These were the combinations behind the checks above. Create only those you need. The local runtimes and libraries below are free software. Check separate model and service terms.

| Environment | Components and result | Keep separate because |
| --- | --- | --- |
| Python helpers | [Python](https://www.python.org/about/) 3.12.10 in separate virtual environments for GDScript Toolkit, art and Image-to-PSD. The latter used the three art libraries above plus [attrs](https://github.com/python-attrs/attrs) 26.1.0. The checks above used those environments. | A project may need different library versions. |
| 3D file checks | Local [Node](https://nodejs.org/en) 24.21.0 with bundled npm 11.19.0 and pinned validator and Transform packages. Both ran. | The active user npm version differed. |
| Blender extensions | [Blender Python](https://docs.blender.org/api/current/) 3.13.13. Frame By Plane imported Pillow 12.2.0 and psd-tools 1.17.3. | These differ from the art environment. |
| Portable image server | Bundled Python 3.13.14 and [PyTorch](https://github.com/pytorch/pytorch) 2.14.1+cu130. Startup only. | Preserve the portable runtime. Model compatibility remains untested. |

The [Tripo skill](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/skills/tripo-studio-mcp/SKILL.md) is named `tripo-studio-mcp`. The optional [Spine MCP](https://github.com/UmutFarukDilli/spine-mcp) connection and [Spine-SKILL](https://github.com/zxzAndyMAC/Spine-SKILL) instructions are free community projects. Neither was installed or tested. They do not include the paid editor. The optional [Playwright skill](https://github.com/openai/skills/blob/main/skills/.curated/playwright/SKILL.md) was also untested. Check the publisher for its terms.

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
| Engine | [Godot demos](https://github.com/godotengine/godot-demo-projects), [command line and export](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html), [GUT commands](https://gut.readthedocs.io/en/latest/Command-Line.html), [version control](https://docs.godotengine.org/en/stable/tutorials/best_practices/version_control_systems.html) and [3D formats](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html). Match the docs to the project version. |
| Assets and rights | [Kenney](https://kenney.nl/assets), [Poly Haven](https://polyhaven.com/), [Godot notices](https://godotengine.org/license/), [Tripo setup](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/INSTALL.md), [Studio credits](https://www.tripo3d.ai/product-doc/studio/mcp/mcp-guide) and [Tripo terms](https://www.tripo3d.ai/terms). Check the specific pack and intended use. |
| Avatar compatibility | [VRM overview](https://vrm.dev/en/vrm/vrm_features/), [VRM Add-on](https://vrm-addon-for-blender.info/en-us/), [VSeeFace](https://www.vseeface.icu/) and [MediaPipe Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker) help you choose an export and map expressions. |
