# Game and asset workflow

These defaults are a starting point. Change them to fit the project. Follow the current request and project instructions. Apply only the sections that fit. Loading this file never authorizes setup, purchases, uploads or a new project.

## Find the tools first

If a private toolkit is configured, use the folder in the startup instructions. Otherwise work directly with the project and skip the lookup. The default is `%USERPROFILE%\GameDev\Toolkit`. The private `TOOLS.md` describes local checks. The companion `tools.json` holds paths. If you are reading the public kit, its tool list describes a past test elsewhere.

```powershell
$Toolkit = Join-Path $env:USERPROFILE 'GameDev\Toolkit'
$Inventory = Join-Path $Toolkit 'TOOLS.md'
$Index = Join-Path $Toolkit 'tools.json'
if (Test-Path -LiteralPath $Inventory) {
    Get-Content -LiteralPath $Inventory -Encoding UTF8
}
if (Test-Path -LiteralPath $Index) {
    $Tools = (Get-Content -LiteralPath $Index -Raw -Encoding UTF8 | ConvertFrom-Json).tools
    $Godot = $Tools.godot.executable
    $Blender = $Tools.blender.executable
}
```

Adjust the first line for a custom folder. In Windows Subsystem for Linux, use the corresponding mounted path. Check the needed programs and connections in the working session. If an entry is stale, check the local installation, the shell's search path and client registrations. Look in `Apps` for portable software, `Integrations` for add-ons and `Envs` for isolated packages. Use an available alternative when appropriate. Don't reinstall the suite.

## Choose the work

For a new game, the [incremental or idle form](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/templates/Incremental_Game_Brief.html) and [roguelike or roguelite form](https://brycegordon101-rgb.github.io/ai-gamedev-starter-kit/templates/Roguelike_Game_Brief.html) are optional. Plain text versions are on GitHub for [incremental games](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/blob/main/templates/Incremental_Game_Brief.md) and [roguelikes](https://github.com/brycegordon101-rgb/ai-gamedev-starter-kit/blob/main/templates/Roguelike_Game_Brief.md).

Read the brief, project rules, design decisions and last handoff. Check version control status where allowed. Preserve unfinished work, other files, existing tools and engine versions. Use the roles from the chosen setup. Delegate only with authorization. A single assistant can do the full job.

| Request | First step | Finish when |
| --- | --- | --- |
| Advice or plan | Answer the question or outline the decisions. | The requested advice is clear. Leave files untouched. |
| Fix, balance change or mod | Reproduce the problem in the existing game or host. | The fix works, the old failure has a repeatable test and saves still load. |
| New game | Describe what a player does in the first minute. Ask for [references](#start-from-references). | The requested scope is playable and checked. |
| Asset, animation, avatar or tool | Confirm the target format, size and destination. Ask for [references](#start-from-references). Make one sample. | It works in its destination and editable sources are available. Skip game stages. |

Respect the engine chosen in the brief or existing project. If the choice is unresolved, propose an engine and confirm before changing tools or starting the build. For an alternative engine, use its official documentation and adapt tests, export steps and asset pipelines rather than assuming Godot commands apply. See [engine references](TOOLS.md#game-engines-and-frameworks).

For a new PC game without an engine preference, suggested defaults are Godot 4 standard, typed GDScript (Godot code with declared value types) and Windows. Git for change history is optional. Use only available, approved tools. Defer extras until needed. Pick 2D, layers that suggest depth (2.5D), or full 3D to fit the idea. Start small. One room, one choice and an immediate retry may be enough. Add networking, servers, permanent upgrades or large worlds only when the brief needs them.

Make small reversible assumptions explicit. Ask about decisions that materially change the idea, cost, rights or an irreversible action. Keep project decisions local. For a new game being built, record the brief, engine version, project-relative paths and commands in concise project instructions. Preserve existing instructions. A portable fallback can live in `docs/GAME_BASELINE.md`, referenced by `AGENTS.md` or `CLAUDE.md`. If both clients need the same guidance, check which file Codex reads, including overrides. Only add a Claude import if that file is not already loaded. Keep private paths and machine data out of shared files.

### Match the process to the size

Write a short project baseline from the brief. Cover the goal, genre, engine and version, platform, controls, target resolution and speed, look, main loop, budget, rights, tests and what finished means. Mark which points are decided and which are proposals. Don't change an established project to fit this document.

| Size | Approach |
| --- | --- |
| Small fix, mod or asset | Reproduce the problem or make one sample. Edit only what's needed and test that feature. Skip unrelated stages. |
| Prototype or game jam | One playable loop and one representative look. Prove the riskiest idea, export and improve. |
| Full indie game | Milestones, one polished slice, content in batches, repeatable tests, speed targets and a release checklist. |
| Long-lived or large game | Add technical and art baselines, versioned saves and assets, checks on every change and a plan for updates. |

Before a new kind of work, run one small sample through every step, for example concept, 3D model, Blender, engine and export. Record time, cost, quality and problems. A tool guide is not proof that the steps work together on this PC.

### Coordinate only when needed

If several people or assistants are involved, divide only independent tasks. Give each a player-facing goal, inputs, files, constraints, acceptance check and expected return. Assign a single writer to each shared scene, import setting, project configuration, editable binary and live editor. Use separate working copies if changes could collide. One person or assistant integrates and retests the combined result. Avoid recursive delegation. Never silently change model, provider, reasoning setting or billing.

For longer builds, freeze a playable version before large changes. Give each worker a written assignment that lists the files it owns. See [running several workers](setups/claude-and-codex.md#run-several-workers).

If the user is working on the same computer, keep assistants from taking over the mouse, keyboard or screen without permission. Give each background task a short plain name that says what it is doing. Follow the user's preference for progress updates.

Return changes, commands, observations, useful private images or replays, risks and reproduction steps. Review failures against the original request. Fix and repeat the affected checks.

With several assistants, one cycle looks like this:

1. **Plan.** The director reads the brief and last handoff. It picks the next playable milestone, says what is out of scope and writes checks that can pass or fail.
2. **Assign.** Give out only independent tasks. Name the inputs, reference images, owned files, tests and expected report. Use separate Git worktrees when files could collide.
3. **Build.** Workers change and test their own part in the real project. They never buy, publish, install or widen the task on their own.
4. **Combine.** One assistant joins the changes in a single copy, runs the affected tests and plays the result.
5. **Review.** The director compares the evidence with the brief and asks for specific fixes. A second opinion from a different model helps at big milestones, not after every small edit.
6. **Hand off.** Update the notes and choose the next task. The user decides anything that changes scope, rights, cost or creative direction.

Match the assistant to the difficulty of the task, not the number of files. Use the strongest available model for complex gameplay, 3D and visual problems, a balanced one for everyday features and a light one for formatting and inventories. Move up when a task fails a meaningful check. Ask before changing an agreed model, provider or plan.

### Find extra skills when needed

A skill is a set of instructions, sometimes with scripts, that helps an assistant with specialist work. Use suitable installed skills first. Look for another only when a new kind of task needs it or the current method keeps failing.

[Find Skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) is one optional way to search, also listed on [skills.sh](https://skills.sh/). Its command line tool needs Node.js 22.20 or newer. The first run downloads it, so get the user's permission before running these:

```powershell
npx skills find "Godot GDScript testing"
npx skills find "Blender Python rigging"
```

Before adding any skill:

1. **Need.** Name the task it improves. Check that it fits the engine version and doesn't repeat what is already installed.
2. **Source.** Check the publisher, licence, version and recent upkeep. Stars and install counts are weak evidence.
3. **Contents.** Read the whole `SKILL.md` and every script it uses, without running them. Reject anything that asks for passwords or keys, hides costs, uploads files or needs broad access without a good reason.
4. **Permission.** Tell the user the benefit, risks and where it would be installed. Wait for a yes before installing, updating or removing it. Prefer this project only and a fixed version.
5. **Test.** Try it on one small sample. Keep it only if the result is better.

Loading this document never installs a skill.

### Spending and privacy

Default allowance is **zero money and zero credits**. Use local assets first. If a paid step would help, estimate the whole batch and request one explicit limit. Stay within it. Uploading private artwork needs separate permission. Never buy credits, start a trial or switch billing automatically.

For optional Tripo work, use the [Studio connection](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/INSTALL.md) and `tripo-studio-mcp` skill. The skill gives instructions. MCP (Model Context Protocol) connects the assistant to the service. Check discovery and a read-only list from the client doing the work. Empty success counts. Reuse valid authorization. Distinguish a missing connection, a network failure and expired consent. Allow private sign-in only where needed. Use local assets if unavailable.

One operator submits jobs. Check [Studio credit rules](https://www.tripo3d.ai/product-doc/studio/mcp/mcp-guide) and [terms](https://www.tripo3d.ai/terms), including visibility, first. Each step may cost credits. Examples include generating a model, changing its mesh (the 3D shape), adding textures (surface images), building a rig (pose controls) and adding motion. Keep task and asset references, costs and remaining allowance in a private record. After a timeout, check the original job before retrying. Keep developer billing separate.

## Start from references

An assistant working from its own taste tends to produce stiff hands, instant animations and menus that look like web pages. It can pass every automated check and still look wrong. Use released games as references for anything the player sees, hears or feels. That includes movement, animation, poses, camera, characters, maps, menus, on-screen information, effects, sound and colour.

This applies to new games, new kinds of assets and visual redesigns. Skip it for bug fixes, rule changes and work that already has agreed references. Scale it to the project. A tiny game may need one reference and ten minutes.

### 1. Ask the user first

Before searching, check the brief and project files for references. If there are none, ask once and wait for the answer:

> Do you have any references for how this should look, feel or sound? Games, videos, screenshots, art, music or your own sketches all help. Tell me what you like about each one and anything to avoid. If you don't have any, I can look for some and show you what I find.

- **They have references.** Use those first. Ask what to take from each one if it isn't clear. Offer to search only for topics they don't cover, such as sound or menus.
- **They have none, or ask you to choose.** Search for two to four released games per topic that suit the genre, camera and art style. Show a short list with a reason for each. Get the user's agreement before building from it.
- **They want something original.** Respect that. Use references only for timing, readability and technique, or skip them if asked.

Never search for or replace references silently. Don't ask again for each asset once the list is agreed. Ask again only when a new kind of work has no reference.

### 2. Study them properly

1. **Look at the real thing.** Prefer gameplay footage and screenshots to reviews and store pages. For motion, compare several frames of one action. If the assistant can't open videos or see images, say so and ask the user for screenshots or a description. Never describe footage from its title. Don't bypass sign-ins, paywalls or bot checks.
2. **Ask three questions.** What does the game do? Why does it work? How is it made?
3. **Write down targets.** Keep them in a short file such as `docs/references.md`. Useful targets include position and size as a share of the screen, duration in seconds, movement speed, dark and bright areas, main colours, text size and spacing. Label each one measured, documented or estimated. Measure your own game the same way to find the difference.
4. **Keep references private.** Store captured images outside version control and out of the released game.

### 3. Match, then compare

1. **Make one sample.** Build one pose, animation, screen or sound. Give whoever builds it the actual reference images along with the written targets.
2. **Put them side by side.** Compare at the same size, in the real game camera. Judge motion from frames at the same moments, and sound by listening. Check pose, proportion, timing, layout and mood.
3. **List what still differs.** A fresh reviewer who hasn't seen the project is useful here. Passing tests alone does not finish visual work. The user has the final say.
4. **Research when stuck.** If the target is clear but the method isn't, look for how others achieved that exact result with the available tools. Check tutorials, documentation, skills and add-ons. Try the best option on one sample. Ask before installing, downloading or paying for anything. Don't lower the target quietly.
5. **Fix the cause.** Rebuild a weak sample rather than hiding the problem. Do this before making the rest of the set. Keep the parts the user already likes.

Learn structure, timing and technique. Don't copy another work's art, characters, logos, music, sounds, lettering or text.

### Questions for each topic

| Topic | Compare with the reference |
| --- | --- |
| Movement and camera | Walk and run speed, time to start and stop, jump and slide length, field of view, camera sway |
| Hands and held objects | Angle to the camera, how much arm shows, wrist bend, where fingers and palm really touch the object |
| Animation | Wind-up, contact, overshoot and settle. Total duration. What moves first |
| Characters and enemies | Outline at play distance, proportions, how they stand out from the background |
| Menus and on-screen information | Share of the screen used, text size, spacing, how one item is marked as selected, what moves behind it |
| Colour and light | Share of dark area, number of strong colours, which colours mean danger and reward |
| Effects | Size, duration, shape changes, light on nearby surfaces, what stays behind |
| Sound | Layers in one sound, number of variations, order of loudness, echo |

Techniques that often help:

- **Hands:** place the object first, then close each finger until its surface touches the object. Keep the wrist nearly straight and adjust the elbow or shoulder instead.
- **Animation:** ease into a movement, overshoot slightly and settle. When handling an object, animate the object first and let the hand follow.
- **Objects with moving parts:** build them from separate pieces with correct pivot points, so they can be animated and swapped.
- **Colour:** a few strong colours stand out against darker, calmer areas. If everything is equally bright, nothing stands out.

## Build in playable stages

A loop is the sequence of actions the player repeats. A build is a runnable copy of the game. Exporting packages it for use outside the editor. At each step, state the visible change and a way it might fail. Build the smallest complete change, run it, use the controls, inspect images and errors, fix and repeat.

| Stage | Make | Check before expanding |
| --- | --- | --- |
| 1. Brief | Describe the player's role, main action, choices, loss, retry, controls, visual direction and one distinctive mechanic. Separate now, later and excluded ideas. | Can you describe the first minute and what might make it fail? |
| 2. Prototype | One runnable scene with clear temporary shapes, input, consequences, an outcome and a restart. | Play a full loop without editor help. Test the riskiest assumption. |
| 3. Look | Agreed [references](#start-from-references), one original style sheet, representative asset and polished screen. | Compare with the references side by side. Check shape, contrast, readable menus and motion through the game camera. Save a private reference frame. |
| 4. Playable slice | Finish one encounter, level or round with sound, feedback, rewards, menus and replay. | Run the export. Can a new player find the goal? Record confusion. |
| 5. Expand | Add distinct choices, content and progression in small batches. Put tuning values in editable data. | Replay earlier tests after each batch. Measure balance. |
| 6. Deliver | Package a clean build, controls, credits, known issues and repeatable export steps. | Launch separately. Try start, play, loss, restart, progress and exit where applicable. |

At each milestone:

- Play the combined game. Look at real screenshots and motion, not only test results.
- Keep the last good playable build before big changes.
- Update the next goal, risks, checks and what is out of scope.
- Leave time for playtesting, joining work together and polish.
- Rethink the tools only when something changes or keeps failing, such as a new platform, slower performance or unexpectedly costly assets.

## Engineering

- Separate simulation (the rules that change game state) from drawing and sound. Map controls and tests to the same named actions. In Godot use InputMap for controls, small scenes for reusable parts, signals for events and typed Resources for data. Give shared state a clear start and end.
- Give saved content stable identifiers. Keep changing run data separate from fixed definitions. A seed is a starting value that lets you repeat a random sequence. Record it and the player actions. Keep visual randomness separate from gameplay. Reject impossible generated states.
- Make timed movement, popups and background work safe to cancel. Finish a gameplay action exactly once even if its animation is interrupted or skipped. Prevent double clicks and stale event listeners. Test pause, lost focus, scene changes, retry and different frame rates.
- Version the save format. Test save and reload, older or damaged files and interrupted writes with disposable saves. Protect actual player data.
- Follow project version control conventions. Keep reproducible inputs and required Godot metadata. Exclude caches, secrets, machine paths and temporary builds. Choose large file storage deliberately. Keep versions of editable binary assets. Never force a reset, rewrite history or push without authorization.
- Prefer the existing test runner. A unit test checks one small behaviour at a time. For Godot, run rule tests with a compatible version of GUT (Godot Unit Test). Use GDScript Toolkit to check changed scripts for code and formatting problems. Use the Godot Agent Kit only in a trusted test project. Otherwise replay inputs and capture frames in a development scene. For web games, use the project's browser tests or Playwright with an isolated profile.

## Assets and animation

Make one example and verify the import before processing a batch. Keep a short art guide with references, colours, type, proportions, scale, lines, lighting, camera, materials and interface states. Approve one consistent character design before making extra angles. For complex 3D work, align front, side and back views at the same scale. A simple prop may need only one view.

| Need | Starting tools | What to check |
| --- | --- | --- |
| Icons, cards and user interface | Inkscape for scalable shapes, Krita for painting, Pillow and NumPy for repeatable layouts. Keep text in the engine where practical. | Longest real label, hover, selection, disabled state and keyboard focus at actual sizes. |
| Pixel art | Pixelorama and transparent PNG sheets. Record frame size, origin and duration. | Check pixel alignment, filtering, stray pixels from adjacent frames and movement through the game camera. |
| Layered animation | Krita, psd-tools, optional Image-to-PSD, Godot Skeleton2D and AnimationPlayer. Frame By Plane can move layers at different speeds for depth. | Paint hidden areas that motion exposes. Check edges on dark and light backgrounds. Watch three cycles. Use Spine tools only with compatible licensed access. |
| Local image processing | ComfyUI with compatible models. SAM can select areas. Qwen Image Layered can separate layers. | Check rights, memory needs, identity, hidden parts and unintended changes. Inspect each layer. |
| 3D props and characters | Start with simple Blender shapes. Use Material Maker for textures and Rigify or an existing skeleton for motion. Use online generation only within the approved budget. | Compare proportions, outline, joints and materials against the reference under game lighting. |
| Audio | Use original or cleared recordings. Edit in Audacity, create original music projects in LMMS and convert or inspect with FFmpeg and FFprobe. For local AI effects or recorded instruments see [sound and music](#sound-and-music). | Listen in game. Check mixer groups, loop seams, overlapping voices, volume controls and sample rights. |

### From concept to finished 3D asset

Use Blender for buildings, simple props, collision shapes and anything repeatable. Online generation suits complex organic shapes such as characters and creatures, if a budget is approved. An attractive generated model is not automatically ready for a game.

1. **Concept.** Settle the outline, proportions, scale, materials and camera distance from the agreed [references](#start-from-references). Approve one master design before variations. For complex characters, make matching front, side and back views.
2. **One sample.** Make or generate a single model. Check the price first if it uses credits. After a timeout, look up the original job instead of paying twice.
3. **Clean up.** In Blender, fix scale, direction, surface normals, texture coordinates, materials and mesh structure. Separate moving parts. Set detail limits from measured speed on the target PC. Render several angles and compare them with the approved design.
4. **Rig and animate.** Try an existing skeleton, Rigify or an approved automatic rig for humanoids. Use custom bones for unusual creatures. [Mixamo](https://www.mixamo.com/) motion is an option if its current terms suit the project. Test bending at shoulders, elbows, hips, knees and hands. Name a separate clip for each action. Repair a bad animation instead of generating it again and again.
5. **Bring into the engine.** Keep the editable source and export a tested game file. Check materials, scale, clips and speed through the game camera.
6. **Review.** Look at turning views, key poses, game screenshots and a short recording. Passing an import check is not enough. The user judges the look. Record the source, rights, cost and known limits.

For repeatable Blender work, use a reviewed script without opening a window. Save to a new file, never over the original. Set each variable to a checked local path first.

```powershell
& $Blender --background $SourceBlend --python-exit-code 1 --python $Script
```

Check the exit code, warnings and output, then look at a rendered preview. See [Blender’s scripting tips](https://docs.blender.org/api/main/info_tips_and_tricks.html).

### 3D files and motion

Keep editable Blender files outside the engine import tree when exporting explicitly. For Godot, prefer glTF 2.0, a format for sharing 3D scenes. A GLB packs that scene into one binary file. Check units, placement, rotation, scale, origin, surface directions (normals), UVs (coordinates that place a texture on a surface), material channels, resolution and transparency. Inspect the skeleton, how bones pull the mesh (weights), clip names and motion of the root bone. Check collision and simpler distant models where relevant.

Validate with the Khronos glTF Validator. Use glTF Transform on a copy only when it improves a measured target and the result still works. Attach behaviour and collisions to a separate parent or inherited scene so reimporting cannot erase them. Prefer reviewed Blender scripts. Live control belongs in an isolated trusted session.

For loops, match pose and speed across the cut. Export unique frames without duplicating the endpoint. Check feet stay planted, hands touch the right objects, parts do not pass through each other and the motion reads at play speed. Keep the source rig, intermediate work and final export separate.

### Sound and music

Measurements can catch clipping, clicks and uneven loudness. They can't tell you whether a sound is pleasant. A person decides.

1. **Pick with your ears.** Make several takes of one sound. Put them on a small local page with play buttons and choose before making the rest.
2. **Describe the recording as well as the object.** For example “one soft paper page turn, close, dry, quiet room, no music”. Keep the description, length and seed so you can make it again.
3. **Use small variations.** Repeated actions need three to six versions. Avoid playing the same one twice in a row. Buttons that are pressed often need short, soft sounds. A long hiss soon becomes tiring.
4. **Listen to the whole mix.** Try rapid clicks, overlapping sounds, music under effects, muted sound and each volume slider.
5. **For music, agree on one piece first.** Settle its mood and speed before scoring other rooms. A short shared melody can tie rooms together while the instruments and tempo change.

Record the model, licence and any AI use for each file. See the [Steam content survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey) before selling there.

### Asset records

Track source, creator, licence, credit wording, permitted uses, edits, any AI tool or private task reference and export path. Keep private records separate from public credits. Verify each pack from [Kenney](https://kenney.nl/assets), [Poly Haven](https://polyhaven.com/) or another source. Never assume exclusive rights or private generation. Include [Godot notices](https://godotengine.org/license/) and required third-party credits before distribution.

## Game feel and playtesting

- Show an immediate response and a clear consequence. Use anticipation, movement, impact and sound selectively. Explain why an action failed and how to recover. Separate cosmetic timing from the rules. Offer reduced motion and avoid forced screen shake.
- For a resizable PC game, try 1280×720, 1920×1080 and 2560×1440. Check on-screen information, tooltips, focus order, text scaling, mouse, keyboard and supported controllers. Never rely on colour alone. Keep essential information visible during effects.
- Give a fresh tester only the build and normal controls. Record first actions, expectations and confusion. An automated player can find stalls. Ask humans about enjoyment and difficulty.
- Measure a busy scene before and after optimization. Keep the test environment, build type, resolution, slow frames, processor and graphics limits and memory use in private notes. At 60 frames per second each frame has about 16.7 milliseconds. Use the real target and measure the exported build. Editor averages can hide pauses.

## Genre checks

Choose only relevant checks. A game can combine several sections.

### Roguelikes and roguelites

These games revolve around separate attempts called runs. Some carry progress between runs.

1. Handcraft a short run before building a generator. Give the player a threat, route or upgrade choice, consequence, win or death and quick restart. The first upgrade should change how they play.
2. Specify what resets or persists on death, victory, abandonment, retry and quitting mid-run. Keep profile and run data separate. If unlocks exist, grant each once and isolate profiles.
3. Keep the version, seed and actions. Separate map, loot and combat random sequences when useful. Replay after saving, loading, changing animation speed and unloading rooms. Save a small failing example before fixing it.
4. Check routes from start to every required objective and exit. Keys must be reachable before locks. Reject unsafe starts, empty required choices and states where play continues but progress is impossible. Limit retries and supply a known-good layout. For waves, check safe spawning, completion, access to rewards and recovery time.
5. Repeat a small fixed set of seeds after changes. For cheap generators, expand to hundreds when useful. Count impossible runs separately from hard ones. Play easy, typical and extreme examples. Scale testing to the project.

### Incremental and idle games

These games grow resources over time, sometimes while closed.

1. Prove one resource, a manual or automatic source, two purchases and a visible change in production. Show balance, rate per second, cost, effect and time to afford. Add currencies, automation or offline gains only if they improve the loop.
2. Run the economy independently of drawing. Supply elapsed time from a controllable clock. Compare one long advance with many short advances. Apply rate changes at their boundaries. Use formulas or limited steps for long gaps.
3. Test exact prices, insufficient funds, rising prices, rounding, bulk versus repeated buys, Buy Max, zero rates and huge values. Catch negative balances, overflow, invalid numbers and inconsistent units. Add a large-number system only when precision requires it.
4. Define any offline cap and payout rate. Simulate no gap, a short gap, overnight, a long absence, clocks moving backwards, daylight-saving changes and rapid reopening. Save the payout and credited time together. Crashing or reloading must never pay twice. Show the calculation.
5. Prestige means resetting progress for a lasting benefit. Preview gains and losses. Test cancellation, repeated clicks, saving and time to regain the old milestone. Compare strategies and measure time to the first decision, upgrades, automation and reset. Flag long waits or a single dominant choice. Play to judge pacing.
6. Simulate different habits. Include someone who buys whatever is cheapest, a careful planner, someone who ignores the skill tree and someone who checks in twice a day. One “typical” player can hide a game that ends in half the intended time.
7. Compare each upgrade's preview with the real rate after buying. A purchase should never look like a loss or cause one. Watch for bonuses that reset when the player buys something.
8. Make every reset pay for at least one change the player notices within a minute. Show the reward, let them undo skill choices and tell them when they pass their old record.

### Deckbuilders

Start with one fight, a few distinct cards, visible enemy intentions, an end-turn control and a reward that affects a second fight.

- Test drawing, discarding, exhausting a card (removing it for the fight), reshuffling, energy, targeting, cancellation, lethal hits and status timing. Keep initial values easy to adjust.
- Define the order of simultaneous effects, deaths, turn changes and effects that trigger one another. Resolve each once. Test a delayed last kill, player death during a chain, a missing target, a full hand, empty deck and empty reward pool. Limit chains and keep a short event sequence if play stalls.
- Replay the same seed and inputs with normal, fast and skipped animation. Compare final state and ensure controls unlock. Save between encounters, restore, take boss rewards, win and start again.
- Before adding many cards, compare simple legal strategies on the same seeds. Count runs, wins, turns per encounter, damage, unusable draws, ignored rewards and stalls. Replay unusual results. Automated tests can reveal exploits. Human players judge the choices.

## Standalone characters and virtual avatars

Use only the outputs requested. If both a rendered clip and an interactive avatar are needed, derive them from one editable master. Use an original character with its own facial features. Keep real camera imagery off the character. Skip game scaffolding and broadcast setup.

1. **Design.** Inspect references, outline, proportions, expressions and final close-up size. Mark inferred details. Agree on the identity before making expensive variations.
2. **Test the destination.** For humanoids, try a simple rig with the viewer's supported [VRM avatar format](https://vrm.dev/en/vrm/vrm_features/). [VSeeFace](https://www.vseeface.icu/) requires VRM 0.x and cannot load VRM 1.0. Recheck the viewer’s requirements before installing or exporting. For unusual shapes, consider custom bones and shape keys (saved mesh poses) in a lightweight viewer. A body rig alone cannot track a face.
3. **Make the master.** Keep editable geometry, texture coordinates, textures, materials and animation controls in Blender. Inspect eyelids, mouth interior, bending, hair and accessories at display size.
4. **Set up expressions.** Start with sliders for neutral, turn, tilt, nod, independent blinks, gaze, brows, jaw, smile and vowel shapes. Combine them and fix overlaps. Adapt signals to the design. Only request camera or microphone access for an authorized live test. A local tracker such as [MediaPipe Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker) needs a compatible viewer or adapter. Map and smooth numerical values. Never save or upload camera frames.
5. **Render a clip.** Preserve existing layout and lettering. Add natural blinks, small idle gestures and secondary motion. Preview a short loop before variants. Render offline at delivery size. Check three cycles for visible cuts. Keep a clean reusable animation.
6. **Prepare a live version.** Trim textures, materials and bones while retaining expressions. Test the exact viewer version, neutral calibration, speech, blinking while smiling, turns, tracking loss, neutral fallback and recovery. Measure frame times alongside the intended application where available. Deliver the master, runtime file, expression map and calibration notes. Distinguish slider checks from live tracking.

## Evidence and handoff

Use only relevant checks. For a Godot game, set `$Godot` to the verified console executable, `$Project` to the folder containing `project.godot`, `$Preset` to the exact Windows export preset and `$Exe` to a new absolute output filename in a separate existing build folder. Run these PowerShell commands individually. The middle one assumes the GUT add-on and tests are present.

```powershell
& $Godot --headless --path $Project --import
& $Godot --headless --path $Project -s res://addons/gut/gut_cmdln.gd -gdir=res://tests -ginclude_subdirs -gexit
& $Godot --headless --path $Project --export-release $Preset $Exe
```

Check `$LASTEXITCODE` and messages after each command. Verify the discovered test count. Zero tests cannot pass. Check changed scripts with the project's linter and formatting checks. Run the graphical build and exercise it. Exclude development bridges, test endpoints, credentials, private source art and unused fixtures from release files.

| Claim | Evidence needed |
| --- | --- |
| Inspected | Name the files or settings read. |
| Headless tests passed | Give the command, test count and outcome without a window. |
| Visually checked | Identify a rendered frame you examined and what it showed. |
| Controls exercised | Give the input and state change. Say whether input was automated or human. |
| Export played | Launch the packaged build outside the editor. Describe the interaction, outcome and who or what tested it. |

A useful worker report is short. It names the goal, changed files, commands and results, what the player now sees, costs, limits and the next decision. Show before and after images for visual changes. For gameplay, include a seed or list of inputs that repeats the result. Tests without a window cannot prove that something looks, feels or sounds good.

Keep a compact private record of the build, seed, inputs and helpful captures where appropriate. Mark skipped or blocked checks. Fix and rerun failures. At a substantial stopping point, update the existing handoff or `docs/HANDOFF.md`. Include current goal, what works, accepted creative choices, changed files, run, test and export instructions, reproducible issues, budget used and the next task. Keep it free of secrets. On return, compare it with the files and version control state.

## After release

For a game that will keep growing, keep the released build and its version, packaging steps, decisions, asset licences, save format notes and known issues. Make small updates that can be undone. Test old saves and normal play before each one. Try new tool or engine versions in a separate copy first. Keep editable sources. A passing local build is not permission to publish.

Write down lessons that would help the next game, such as a reliable rigging script. Don't turn one project's choices into rules for every project.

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
