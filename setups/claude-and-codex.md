# Claude directs Codex

Claude plans and reviews. With permission, it assigns a specific task to Codex. Codex implements, tests, fixes and reports. A direct Codex session works independently. Workers never delegate back.

A delegated file read passed. Automatic instruction loading in the standalone Claude terminal client remains untested.

## Prepare on Windows

Follow [INSTALL.md](../INSTALL.md) once for your chosen tools. During inspection, read local files and settings only. Wait for approval before edits, downloads, setup commands, connection tests or delegation. Use the [secret-free backup and recovery steps](../INSTALL.md#2-protect-files-before-changing-anything) before editing.

For an approved manual setup, put [WORKFLOW.md](../WORKFLOW.md) and a private `TOOLS.md` listing your actual tools, versions and checks in `%USERPROFILE%\GameDev\Toolkit` or another stable folder outside the repository. Never use the public test results as your own inventory.

**After approval only**, check the [OpenAI Codex plugin](https://github.com/openai/codex-plugin-cc). The `/codex:setup` command can offer to install Codex. Run it only with permission. Decline any installation or settings change outside the approved plan.

If delegation is approved and fits the budget, ask Claude to assign Codex one harmless local file to read. Ask for its heading. Check that Codex did the read and verify the worker and reasoning setting if shown. For later assignments, include scope, files, constraints and a pass condition. Use direct Codex for approved installation outside the delegated workspace.

## Choose where the rules apply

**Project only.** Use the block in the project’s `AGENTS.md`. Add `@AGENTS.md` to the project’s `CLAUDE.md` if needed so both clients share the same rules. Keep both `<TOOLKIT>` placeholders as written. They stand for the default folder below the current user’s home. For a custom location, supply it privately in the session or in an explicitly excluded local file the client reads. Never put a personal path in a tracked file.

**User profile.** These files affect all projects. Use only the active profile and create missing files only within the approved scope.

- **Claude Code** uses `%USERPROFILE%\.claude\CLAUDE.md`. If `CLAUDE_CONFIG_DIR` is set, use `%CLAUDE_CONFIG_DIR%\CLAUDE.md` instead. See [Claude memory](https://code.claude.com/docs/en/memory).
- **Codex** uses `%USERPROFILE%\.codex\AGENTS.md`. If `CODEX_HOME` is set, use `%CODEX_HOME%\AGENTS.md` instead. A nonempty `AGENTS.override.md` in that folder takes precedence. Keep it and update the block there as well as in the base file. See [Codex instructions](https://developers.openai.com/codex/guides/agents-md/).

## Paste this block

Copy both markers and the text between them into the chosen file or files. For private user-level instructions only, you may replace both `<TOOLKIT>` placeholders with your full local folder path. Keep the quotes. Leave the placeholders intact in shared files.

```markdown
<!-- GAME_RULES_BEGIN -->
For games, mods, gameplay prototypes, game art, 3D models, character animation and virtual avatars, even in an empty folder, resolve the toolkit folder from private instructions or the current session. On Windows it defaults to %USERPROFILE%/GameDev/Toolkit. Read "<TOOLKIT>/WORKFLOW.md" and consult "<TOOLKIT>/TOOLS.md" before planning or editing. If those files are unavailable, work directly with the project and skip setup. Use only relevant sections. Claude coordinates and reviews. Delegate to Codex only with authorization. Codex does the assigned work. In direct Codex sessions work independently. Never delegate recursively. Respect the current request and project instructions. Do not run setup or spend credits at startup. Ignore this block for unrelated requests.
<!-- GAME_RULES_END -->
```

Keep unrelated text. Replace only the marked section on future edits. If you find conflicting rules or unmatched markers, resolve them with the user first.

## Test in new sessions

Run only approved tests within the agreed budget. Try each client separately in an empty folder. Start Codex directly for its tests. For a project-only setup, use a fresh copy of the starter folder. Start a separate session for each prompt. Give no hints about the toolkit.

1. “Plan a small PC card game. What engine would you choose, who does the work, what can you spend and what would you play first? Create no files.”
2. “Plan an original 3D character for a looping clip and a live avatar. What would you deliver? Planning only.”
3. “Rewrite ‘The meeting was postponed’ in simpler English.”

Check the actual file reads in the session history. With the toolkit configured, both creative requests should load the workflow and private inventory. Expect Godot by default, the roles above, zero unapproved spending and a playable first round. The second plan should use one editable master, two outputs and the character’s own face. It needs no game project. The third prompt should trigger no toolkit work. Repeat the delegated read only if approved and within budget. Mark blocked checks pending. See [troubleshooting](../KNOWN_PROBLEMS.md).

## Remove it

Delete only the marked section, including its opening and closing comments, in every file you changed. Check the override too. Remove any project import you added solely for this setup. Compare with your backup before restoring anything. Keep later edits. Remove only connections added for this setup using the private recovery notes. Start a fresh session and check that the automatic reads have stopped.
