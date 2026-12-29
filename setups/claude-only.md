# Claude only

Claude plans, implements, checks the result and reports any gaps. Skip Codex and the delegation plugin.

The Claude-only setup is untested. For a 3D game, [check the Blender model in the running game](../START_HERE.md#5-save-instructions-and-finish-a-sample).

## Prepare on Windows

For [first setup](../START_HERE.md), use the scope, instruction block and loading check below. Skip advanced installs and delegation. For custom tools and tests, follow [INSTALL.md](../INSTALL.md). Read-only checks may include the public kit and publisher details such as download sizes. Wait for plan approval before edits, software downloads, setup commands, connection tests or delegation. [Back up safely](../INSTALL.md#2-protect-files-before-changing-anything) before editing.

Before the plan, [inspect existing instructions and propose one merge](../INSTALL.md#plan-the-instruction-merge). After approval, [preserve and validate the private workflow and inventory](../INSTALL.md#4-save-local-results-and-register-the-workflow). Never use the public test results as your own inventory.

## Choose where the rules apply

**Project only.** Use the approved starter’s `CLAUDE.md`. Check inherited files, existing `@AGENTS.md` imports and any automatically loaded `AGENTS.md` first. Reuse an equivalent block. Avoid hiding existing guidance when adding `CLAUDE.md`. Include any needed import in the plan. Leave Codex files alone.

Keep both `<TOOLKIT>` placeholders as written. This is intentional, and the assistant fills them in when it reads the block. They stand for the default folder below the current user’s home. For a custom location, supply it privately in the session or in an explicitly excluded local file the client reads. Never put a personal path in a tracked file.

**User profile.** These files affect all projects. Use only the active profile and create missing files only within the approved scope.

- **Claude Code** uses `%USERPROFILE%\.claude\CLAUDE.md`. If `CLAUDE_CONFIG_DIR` is set, use `%CLAUDE_CONFIG_DIR%\CLAUDE.md` instead. See [Claude memory](https://code.claude.com/docs/en/memory).

## Paste this block

Apply the approved merge once, including both markers. Skip existing equivalent blocks and imports. For private user-level instructions only, you may replace both `<TOOLKIT>` placeholders with your full local folder path. Keep the quotes. Leave the placeholders intact in shared files.

```markdown
<!-- GAME_RULES_BEGIN -->
For games, mods, gameplay prototypes, game art, 3D models, character animation and virtual avatars, even in an empty folder, resolve the toolkit folder from private instructions or the current session. On Windows it defaults to %USERPROFILE%/GameDev/Toolkit. Read "<TOOLKIT>/WORKFLOW.md" and consult "<TOOLKIT>/TOOLS.md" before planning or editing. If those files are unavailable, work directly with the project and skip setup. Use only relevant sections. Claude plans, performs and reviews the work directly. Do not require Codex or delegate. Respect the current request and project instructions. Do not run setup or spend credits at startup. Ignore this block for unrelated requests.
<!-- GAME_RULES_END -->
```

Keep unrelated text. Change only the agreed section. Stop if the file changed after review or a new conflict appears.

## Test in new sessions

These longer tests are optional and use some of your plan’s limit. Report automatic loading as pending until a fresh session in the selected client confirms the reads. Run only approved tests within the agreed budget. Use a new Claude chat in an empty folder. For a project-only setup, use a fresh copy of the starter folder. Start a separate session for each prompt. Give no hints about the toolkit.

1. “Plan a small PC card game. What engine would you choose, who does the work, what can you spend and what would you play first? Create no files.”
2. “Plan an original 3D character for a looping clip and a live avatar. What would you deliver? Planning only.”
3. “Rewrite ‘The meeting was postponed’ in simpler English.”

Check the actual file reads in the session history. With the toolkit configured, both creative requests should load the workflow and private inventory. Expect Godot by default, the roles above, zero unapproved spending and a playable first round. The second plan should use one editable master, two outputs and the character’s own face. It needs no game project. The third prompt should trigger no toolkit work. Mark blocked checks pending. See [troubleshooting](../KNOWN_PROBLEMS.md).

## Remove it

Remove only blocks you added. If you updated a block, compare with the backup and restore only your changes. Remove any project import you added solely for this setup. Compare with your backup before restoring anything. Keep later edits. Remove only connections added for this setup using the private recovery notes. Start a fresh session and check that the automatic reads have stopped.
