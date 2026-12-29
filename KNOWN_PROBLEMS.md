# Known problems and workarounds

These are observations from the December 2026 checks. A suggested next test is marked where the original check stopped. See [the inventory](TOOLS.md) for exact versions and [the installer](INSTALL.md) for safe test steps.

## The assistant can see a tool but cannot use it

| Symptom | What happened | What to try |
| --- | --- | --- |
| A delegated installer cannot write outside its folder | A delegated read worked. The worker could not approve wider access. | Use a direct local session for the specific approved installer. Keep permission checks in place. |
| A desktop app loads instructions but a terminal client misses them | Desktop loading passed. Automatic loading in the standalone Claude command-line interface (CLI) remains untested. | Check the command path and active profile. Repeat the [setup tests](README.md#choose-your-setup) in that client. |
| A client warns about its home folder | A restricted version check returned a version despite the warning. A local read worked. | Check the working folder and active instruction file, including any override. Test a harmless read. |
| A Tripo connection is listed but cannot read | A read-only check passed in one client. Registration alone does not prove access. | Check the connection name, network and authorization separately in each client. After approval, repeat a read-only list. Skip generation. |
| Different npm versions appear | The user command reported 12.2.0. The package bundled with Node was 11.19.0. | Check the executable and version from the shell doing the work. Pin local project packages. |

## Godot

**GUT (Godot Unit Test) 9.7.1 and Godot 4.8.** Published support reached 4.7.x. The update check printed a misleading `0.0.0` message. A small example on 4.8 passed two tests, failed one deliberately with exit code 1 and passed both after repair. Check the current support table. Use a compatible pair or repeat this test before relying on the combination. Do not count zero discovered tests as a pass.

**Godot Agent Kit 0.2.0 has no authentication.** A local connection can run Godot scripts (GDScript) supplied by another program on the PC. Keep asset and paid AI helpers disabled. Verify local-only access. The live test exercised scene inspection, input, screenshots and messages. Editor commands were outside the test. Use only briefly on a trusted PC and project. Stop the server and confirm that its ports closed. Remove the test's `AgentRuntime` startup entry, plugin registration and `addons/agent_bridge` before export. Reimport and rerun without them. Input replay in a development scene is an alternative.

**Export checks have limits.** Keep a separate `.pck` data file beside its executable. The Windows test used injected input and measured sound activity. It did not establish how the controls felt or how the game sounded. Play and listen manually before release.

## Drawing, textures and audio

- **Material Maker 1.8** loaded its editor with warnings. Command-line 128-pixel exports crashed with `0xC0000005` using both Vulkan and Direct3D 12. No texture was produced. **Unconfirmed next test:** open `examples/metal_pattern_2.ptex`, select the Material node, choose **Export Material**, choose Godot 4 Standard and 128 pixels, then save in a scratch folder. Inspect the base-colour PNG. Window export remains unverified.
- **Pixelorama 1.2.5** crashed with `0xC0000005` when the restricted session could not create its user folders for logs and backups. Normal user access worked. Three windowed and three headless exports matched the original pixels. Use a fresh output filename. Check the PNG even if shader warnings appear.
- **Krita 5.3.4** timed out in the restricted session. A normal user run passed the pixel comparison despite font warnings. Check text separately before relying on it.
- **Inkscape 1.4.4** used default settings because profile and recent-file writes were blocked. The transparent PNG passed. Use `inkscape.com` beside the application for command-line output.
- **psd-tools** can put transparency in a separate mask under an RGB parent. Use RGBA for direct alpha and reopen the file to check both position and transparency. Image-to-PSD gave a warning about an older interface. Its test covered local layers only.
- **Audacity 4.0.2** initialized and opened windows. A hidden window failed to close within six seconds. Only the disposable test process was stopped. **Unconfirmed next test:** open normally, import a short WAV, edit, export to a new file and use **File → Exit**. Do not terminate an editing session with unsaved work.

## 3D, animation and local image models

- **Khronos glTF Validator** had no stable Windows build or stable-tagged npm release in the check. The Node dependency `2.0.0-dev.3.10` passed two valid files and rejected a damaged one. Verify and pin the reviewed package. Do not assume a standalone validator command exists.
- **Blender skills** detected the GPU but reported a device-library warning. No GPU render was proved. Test one frame with the intended rendering settings. **Frame By Plane** loaded, but layered editing and rendering were untested. The **VRM Add-on** exported two formats, but facial motion and tracking were untested.
- **Spine** can use a different editor through its launcher. Use `-u 4.2.43` to pin the command-line version for the documented file test. Choose the version appropriate to your own files and use new output names. Check runtime rights before distributing a game.
- **Comfy Desktop** needed interactive first-run choices. The portable alternative started locally and detected the GPU. The archive included six optional preview model files. Startup also worked without them. Before downloading, check the contents and size. Get explicit approval for any bundled model files. No image generation was tested.
- **SAM 2.1 and Qwen Image Layered** had metadata reviews only. File size alone cannot predict memory use. SAM’s guidance favoured Linux under WSL on Windows. The full Qwen model files were about 54 GiB before working memory. Its shared encoder needs a separate terms check. Do not change system features or fetch weights automatically.

**Redistribution gap.** No standalone licence was found for [Image-to-PSD](https://github.com/link-ding/image-to-psd) or the [Tripo skill](https://github.com/Tripo-Developer/Tripo-Studio-MCP). Link only. Check the publisher before reuse.
