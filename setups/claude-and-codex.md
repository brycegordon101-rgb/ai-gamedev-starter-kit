# Claude directs Codex

Claude plans and reviews. With permission, it assigns a specific task to Codex. Codex implements, tests, fixes and reports. A direct Codex session works independently. Workers never delegate back.

Check each client separately. The standalone Claude terminal check is still pending.

## Prepare on Windows

For [first setup](../START_HERE.md), use the scope, instruction block and loading check below. Skip advanced installs and delegation. Setting up instructions for both assistants does not authorize a plugin or delegation. For custom tools and tests, follow [INSTALL.md](../INSTALL.md). Read-only checks may include the public kit and publisher details such as download sizes. Wait for plan approval before edits, software downloads, setup commands, connection tests or delegation. [Back up safely](../INSTALL.md#2-protect-files-before-changing-anything) before editing.

Before the plan, [inspect existing instructions and propose one merge](../INSTALL.md#plan-the-instruction-merge). After approval, [preserve and validate the private workflow and inventory](../INSTALL.md#4-save-local-results-and-register-the-workflow). Never use the public test results as your own inventory.

**Advanced setup only.** If the plan includes delegation, check the [OpenAI Codex plugin](https://github.com/openai/codex-plugin-cc). The `/codex:setup` command can offer to install Codex. Run it only with permission. Decline any installation or settings change outside the approved plan.

If delegation is approved and fits the budget, ask Claude to assign Codex one harmless local file to read. Ask for its heading. Check that Codex did the read and verify the worker and reasoning setting if shown. For later assignments, include scope, files, constraints and a pass condition. Use direct Codex for approved installation outside the delegated workspace.

## Run several workers

This is optional and uses more of your plan. It helps with larger games once the design is agreed.

- Write a short assignment file for each worker. Name the goal, the files it owns, the checks to run and the report you want. Two workers should never own the same file.
- Start with two. Add another only when its work is ready and independent. Use a cheaper model for moving files, formatting and captures.
- Ask Claude to rerun the tests and look at the pictures itself. A worker's report is not proof.
- Codex workers run in a sandbox. Some programs and browser windows may not open there, so test those from Claude's session.
- Archive finished worker chats and stop only helpers that no worker is using. See [known problems](../KNOWN_PROBLEMS.md#the-assistant-can-see-a-tool-but-cannot-use-it).

## Choose where the rules apply

**Project only.** At the approved starter root, put one shared block in the file Codex reads. Use the first nonempty `AGENTS.override.md`, `AGENTS.md` or configured fallback, in that order. Default to `AGENTS.md` if none applies. Check what Claude already loads, including imports. Only if needed, add one import to the project’s `CLAUDE.md` pointing to the effective file, such as `@AGENTS.md` or `@AGENTS.override.md`. Preserve existing guidance. If the override contains Codex-only rules, propose one block per client in the files each reads. Keep any earlier imports intact.

Keep both `<TOOLKIT>` placeholders as written. This is intentional, and the assistant fills them in when it reads the block. They stand for the default folder below the current user’s home. For a custom location, supply it privately in the session or in an explicitly excluded local file the client reads. Never put a personal path in a tracked file.

**User profile.** These files affect all projects. Use only the active profile and create missing files only within the approved scope.

- **Claude Code** uses `%USERPROFILE%\.claude\CLAUDE.md`. If `CLAUDE_CONFIG_DIR` is set, use `%CLAUDE_CONFIG_DIR%\CLAUDE.md` instead. See [Claude memory](https://code.claude.com/docs/en/memory).
- **Codex** uses `%USERPROFILE%\.codex\AGENTS.md`. If `CODEX_HOME` is set, use `%CODEX_HOME%\AGENTS.md` instead. A nonempty `AGENTS.override.md` in that folder takes precedence. Update only the file Codex reads. Leave the inactive file intact. See [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

## Paste this block

Apply the approved merge once, including both markers. Skip existing equivalent blocks and imports. For private user-level instructions only, you may replace both `<TOOLKIT>` placeholders with your full local folder path. Keep the quotes. Leave the placeholders intact in shared files.

```markdown
<!-- GAME_RULES_BEGIN -->
For games, mods, gameplay prototypes, game art, 3D models, character animation and virtual avatars, even in an empty folder, resolve the toolkit folder from private instructions or the current session. On Windows it defaults to %USERPROFILE%/GameDev/Toolkit. Read "<TOOLKIT>/WORKFLOW.md" and consult "<TOOLKIT>/TOOLS.md" before planning or editing. If those files are unavailable, work directly with the project and skip setup. Use only relevant sections. Claude coordinates and reviews. Delegate to Codex only with authorization. Codex does the assigned work. In direct Codex sessions work independently. Never delegate recursively. Respect the current request and project instructions. Do not run setup or spend credits at startup. Ignore this block for unrelated requests.
<!-- GAME_RULES_END -->
```

Keep unrelated text. Change only the agreed section. Stop if the file changed after review or a new conflict appears.

## Test in new sessions

These longer tests are optional and use some of your plan’s limit. Report automatic loading as pending until a fresh session in the selected client confirms the reads. Run only approved tests within the agreed budget. Try each client separately in an empty folder. Start Codex directly for its tests. For a project-only setup, use a fresh copy of the starter folder. Start a separate session for each prompt. Give no hints about the toolkit.

1. “Plan a small PC card game. What engine would you choose, who does the work, what can you spend and what would you play first? Create no files.”
2. “Plan an original 3D character for a looping clip and a live avatar. What would you deliver? Planning only.”
3. “Rewrite ‘The meeting was postponed’ in simpler English.”

Check the actual file reads in the session history. With the toolkit configured, both creative requests should load the workflow and private inventory. Expect Godot by default, the roles above, zero unapproved spending and a playable first round. The second plan should use one editable master, two outputs and the character’s own face. It needs no game project. The third prompt should trigger no toolkit work. Repeat the delegated read only if approved and within budget. Mark blocked checks pending. See [troubleshooting](../KNOWN_PROBLEMS.md).

## Remove it

Remove only blocks you added. If you updated a block, compare with the backup and restore only your changes. Check the override too. Remove any project import you added solely for this setup. Compare with your backup before restoring anything. Keep later edits. Remove only connections added for this setup using the private recovery notes. Start a fresh session and check that the automatic reads have stopped.
