# Known problems and workarounds

This guide combines December 2026 tool checks with troubleshooting steps for optional tools. The new [one-message setup](START_HERE.md) remains untested end to end. See [the inventory](TOOLS.md) for exact versions and [advanced setup](INSTALL.md) for safe test steps.

## The assistant can see a tool but cannot use it

| Symptom | Possible cause | What to try |
| --- | --- | --- |
| A delegated installer cannot write outside its folder | The worker may lack permission to request broader access. | Use a direct local session for the approved installer. Keep permission checks in place. |
| A desktop app loads instructions but a terminal client misses them | Profiles and instruction files can differ. Standalone Claude automatic loading remains unverified. | Check the command path and active profile. Repeat the [setup tests](INSTALL.md#test-the-toolchain) in that client. |
| A client warns about its home folder | The current workspace may restrict access. | Check the working folder and effective instruction file, including overrides. Test a harmless read. |
| A Tripo connection is listed but cannot read | Registration alone does not prove access. | Check the connection name, network and authorization in each client. With approval, try a read-only list. Skip generation. |
| A worker has finished but its task still says running | The worker process may not have closed. | Read its last message in the session record. Then stop only that task. |
| A running worker stops when you close another | Workers can share one background helper process. | Check that no worker is active before stopping a helper. Resume the stopped session. Its file changes remain. |
| Finished workers fill the ChatGPT app's chat list | Each assigned task creates its own chat. | Archive finished ones with `codex archive <SESSION_ID>`. If that fails, let the worker's helper close first. |
| Different npm versions appear | A separate npm installation may take priority over the copy bundled with Node. | Check the executable and version from the shell doing the work. Pin local project packages. |

## Godot

**GUT (Godot Unit Test) 9.7.1 and Godot 4.8.** Published support reached 4.7.x. The update check printed a misleading `0.0.0` message. A small example on 4.8 passed two tests, failed one deliberately with exit code 1 and passed both after repair. A larger project later ran 320 tests on the same pair without trouble. Check the current support table. Use a compatible pair or repeat this test before relying on the combination. Do not count zero discovered tests as a pass.

**Godot Agent Kit 0.2.0 has no authentication.** A local connection can run Godot scripts (GDScript) supplied by another program on the PC. Keep asset and paid AI helpers disabled. Verify local-only access. The live test exercised scene inspection, input, screenshots and messages. Editor commands were outside the test. Use only briefly on a trusted PC and project. Stop the server and confirm that its ports closed. Remove the test's `AgentRuntime` startup entry, plugin registration and `addons/agent_bridge` before export. Reimport and rerun without them. Input replay in a development scene is an alternative.

**Export checks have limits.** Keep a separate `.pck` data file beside its executable. The Windows test used injected input and measured sound activity. It did not establish how the controls felt or how the game sounded. Play and listen manually before release.

**Keep tests away from real saves.** Godot stores saves under `%APPDATA%`. Before a test run, point `APPDATA` and `LOCALAPPDATA` at a scratch folder for that process only. Two copies running side by side need separate folders.

## Drawing, textures and audio

- **Material Maker 1.8** loaded its editor with warnings. Command-line 128-pixel exports crashed with `0xC0000005` using both Vulkan and Direct3D 12. No texture was produced. **Unconfirmed next test:** open `examples/metal_pattern_2.ptex`, select the Material node, choose **Export Material**, choose Godot 4 Standard and 128 pixels, then save in a scratch folder. Inspect the base-colour PNG. Window export remains unverified.
- **Pixelorama 1.2.5** crashed with `0xC0000005` when the restricted session could not create its user folders for logs and backups. Normal user access worked. Three windowed and three headless exports matched the original pixels. Use a fresh output filename. Check the PNG even if shader warnings appear.
- **Krita 5.3.4** timed out in the restricted session. A normal user run passed the pixel comparison despite font warnings. Check text separately before relying on it.
- **Inkscape 1.4.4** used default settings because profile and recent-file writes were blocked. The transparent PNG passed. Use `inkscape.com` beside the application for command-line output.
- **psd-tools** can put transparency in a separate mask under an RGB parent. Use RGBA for direct alpha and reopen the file to check both position and transparency. Image-to-PSD gave a warning about an older interface. Its test covered local layers only.
- **Audacity 4.0.2** initialized and opened windows. A hidden window failed to close within six seconds. Only the disposable test process was stopped. **Unconfirmed next test:** open normally, import a short WAV, edit, export to a new file and use **File → Exit**. Do not terminate an editing session with unsaved work.

## Local sound and music

- **Stable Audio 3** refused lengths under one second in the test. Make one second and trim it. Results vary by seed, so make several takes. Long hissing takes can sound like sandpaper when repeated.
- **Qwen2.5-Omni** guessed badly with open questions. Multiple choice was better but still wrong almost half the time. Sounds under about 0.45 seconds were nearly always called a snap or knock. It cannot tell you whether a sound is pleasant.
- **Graphics memory.** On an 8 GB card, ComfyUI and the listener could not run together. Close one before starting the other.
- **sfizz** plays the notes it is given. Repeated notes on one recording sound mechanical. Alternate neighbouring recordings and vary loudness slightly.

## 3D, animation and local image models

- **Khronos glTF Validator** had no stable Windows build or stable-tagged npm release in the check. The Node dependency `2.0.0-dev.3.10` passed two valid files and rejected a damaged one. Verify and pin the reviewed package. Do not assume a standalone validator command exists.
- **Blender skills** detected the GPU but reported a device-library warning. No GPU render was proved. Test one frame with the intended rendering settings. **Frame By Plane** loaded, but layered editing and rendering were untested. The **VRM Add-on** exported two formats, but facial motion and tracking were untested.
- **Spine** can open another editor version through its launcher. With licensed access, [pin the version](https://esotericsoftware.com/spine-command-line-interface) appropriate to your files. Try a disposable export with a new name. Check runtime rights before distributing a game.
- **Comfy Desktop** needed interactive first-run choices. The portable alternative started locally and detected the GPU. The archive included six optional preview model files. Startup also worked without them. Before downloading, check the contents and size. Get explicit approval for any bundled model files. Sound generation worked later. No image generation was tested.
- **SAM 2.1 and Qwen Image Layered** had metadata reviews only. File size alone cannot predict memory use. SAM’s guidance favoured Linux under WSL on Windows. The full Qwen model files were about 54 GiB before working memory. Its shared encoder needs a separate terms check. Do not change system features or fetch weights automatically.

**Redistribution gap.** No standalone licence was found for [Image-to-PSD](https://github.com/link-ding/image-to-psd) or the [Tripo skill](https://github.com/Tripo-Developer/Tripo-Studio-MCP). Link only. Check the publisher before reuse.
