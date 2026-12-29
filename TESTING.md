# Setup testing and compatibility

The one-message setup is an early preview. This page distinguishes recorded results from tests that still need to happen. **A clean Windows end-to-end install has not yet been verified.** The individual tool checks in [TOOLS.md](TOOLS.md) and [KNOWN_PROBLEMS.md](KNOWN_PROBLEMS.md) were performed on one Windows 11 NVIDIA PC in December 2026.

## Compatibility matrix

| Scenario | Status | Required evidence |
| --- | --- | --- |
| Codex only on clean Windows 11 | Pending | Read-only plan, approved install, new-session file reads, version and export check |
| Claude Code only on clean Windows 11 | Pending | Same checks, using Claude Code |
| Claude and Codex on clean Windows 11 | Pending | Both assistants load agreed instructions in fresh sessions; no unapproved delegation |
| Existing compatible Godot installation | Pending | Working installation reused; no silent upgrade |
| Re-run setup | Pending | No duplicate instructions, imports or tool installs |
| Undo setup | Pending | Remove only kit changes; preserve other settings and projects |
| Low disk space or interrupted download | Pending | Stop safely; report recovery steps |
| Asset-only path | Pending | Approved editor only; editable sample and exported output checked |
| Non-Windows or remote session | Pending | Clearly stop before installation |

Tests that only exercise the plan or individual program versions must not be described as full setup passes.

## How to test safely

1. Use a disposable Windows 11 VM or fresh test PC, with a snapshot or recovery point and at least 5 GB free for the default game route. Sign in privately to a permitted assistant in the VM. Do not upload credentials or personal files. Record the kit commit, Windows edition/build, CPU architecture, assistant version and tool versions.
2. Follow the exact prompt in [README.md](README.md). Confirm that before approval the assistant asks three questions, reads the actual files, does not install or write, and proposes exact paths, sizes, verification and recovery.
3. Approve only the proposed default setup. Record prompts, versions, commands, cryptographic verification, editor and export-template checks and any skipped steps. Never disable security to make a test pass.
4. Open a fresh session in the approved project folder. Confirm the intended workflow and inventory were read. Test unrelated instructions separately: they should not trigger the kit.
5. If separately approved, create a **disposable** tiny Godot game in another scratch folder after setup. Import, run, export and play it outside the editor. Record actual outcomes using [WORKFLOW.md](WORKFLOW.md#evidence-and-handoff). The normal setup deliberately creates no sample game.
6. Repeat setup with the same configuration. Check that files are not duplicated or damaged. Then test the documented undo path on the disposable environment. Check that unrelated files and settings survive.
7. Revert the VM or snapshot and repeat for the other assistant paths. Record failed, blocked and pending items separately.

## Report template

- Kit commit:
- Windows version, CPU architecture and GPU (no serial numbers):
- Assistant/client and version:
- Scenario and scope:
- Expected result:
- Actual result:
- Commands and exit codes, with personal paths and secrets removed:
- Reproduction steps:
- What is untested:
- Result: Pass / Fail / Blocked / Pending

Report privately first if a problem exposes credentials or unsafe behaviour. For ordinary issues, use [GitHub Issues](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/issues). Do not post logs with secrets, personal file paths or private content.

## Repository checks

Static repository checks are independent of the Windows installer. They cover local Markdown/HTML links, JSON parsing, and Python and embedded JavaScript syntax. Run `python scripts/check_repository.py` with Python 3 and Node.js available. A green static check does not prove tool installation, game export, browser interaction or fresh-session instruction loading.

