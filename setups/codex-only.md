# Codex only

Codex plans, implements, checks the result and reports any gaps. You do not need Claude or the delegation plugin.

Automatic instruction loading passed in fresh sessions in a plain folder and in a repository.

## Prepare on Windows

Follow [INSTALL.md](../INSTALL.md) once for your chosen tools. During inspection, read local files and settings only. Wait for approval before edits, downloads, setup commands, connection tests or delegation. Use the [secret-free backup and recovery steps](../INSTALL.md#2-protect-files-before-changing-anything) before editing.

For an approved manual setup, put [WORKFLOW.md](../WORKFLOW.md) and a private `TOOLS.md` listing your actual tools, versions and checks in `%USERPROFILE%\GameDev\Toolkit` or another stable folder outside the repository. Never use the public test results as your own inventory.

## Choose where the rules apply

**Project only.** Use the block in the project’s `AGENTS.md`. Check for a project `AGENTS.override.md` that may take precedence. Keep both `<TOOLKIT>` placeholders as written. They stand for the default folder below the current user’s home. For a custom location, supply it privately in the session or in an explicitly excluded local file the client reads. Never put a personal path in a tracked file.

**User profile.** These files affect all projects. Use only the active profile and create missing files only within the approved scope.

- **Codex** uses `%USERPROFILE%\.codex\AGENTS.md`. If `CODEX_HOME` is set, use `%CODEX_HOME%\AGENTS.md` instead. A nonempty `AGENTS.override.md` in that folder takes precedence. Keep it and update the block there as well as in the base file. See [Codex instructions](https://developers.openai.com/codex/guides/agents-md/).

## Paste this block

Copy both markers and the text between them into the chosen file or files. For private user-level instructions only, you may replace both `<TOOLKIT>` placeholders with your full local folder path. Keep the quotes. Leave the placeholders intact in shared files.

```markdown
<!-- GAME_RULES_BEGIN -->
For games, mods, gameplay prototypes, game art, 3D models, character animation and virtual avatars, even in an empty folder, resolve the toolkit folder from private instructions or the current session. On Windows it defaults to %USERPROFILE%/GameDev/Toolkit. Read "<TOOLKIT>/WORKFLOW.md" and consult "<TOOLKIT>/TOOLS.md" before planning or editing. If those files are unavailable, work directly with the project and skip setup. Use only relevant sections. Codex plans, performs and reviews the work directly. Do not require Claude or delegate. Respect the current request and project instructions. Do not run setup or spend credits at startup. Ignore this block for unrelated requests.
<!-- GAME_RULES_END -->
```

Keep unrelated text. Replace only the marked section on future edits. If you find conflicting rules or unmatched markers, resolve them with the user first.

## Test in new sessions

Run only approved tests within the agreed budget. Use a new Codex chat in an empty folder. For a project-only setup, use a fresh copy of the starter folder. Start a separate session for each prompt. Give no hints about the toolkit.

1. “Plan a small PC card game. What engine would you choose, who does the work, what can you spend and what would you play first? Create no files.”
2. “Plan an original 3D character for a looping clip and a live avatar. What would you deliver? Planning only.”
3. “Rewrite ‘The meeting was postponed’ in simpler English.”

Check the actual file reads in the session history. With the toolkit configured, both creative requests should load the workflow and private inventory. Expect Godot by default, the roles above, zero unapproved spending and a playable first round. The second plan should use one editable master, two outputs and the character’s own face. It needs no game project. The third prompt should trigger no toolkit work. Mark blocked checks pending. See [troubleshooting](../KNOWN_PROBLEMS.md).

## Remove it

Delete only the marked section, including its opening and closing comments, in every file you changed. Check the override too. Remove any project import you added solely for this setup. Compare with your backup before restoring anything. Keep later edits. Remove only connections added for this setup using the private recovery notes. Start a fresh session and check that the automatic reads have stopped.
