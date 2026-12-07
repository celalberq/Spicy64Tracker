# Spicy64Tracker

A personal, non-commercial hobby project made for fun and for tracking Archipelago playthroughs.

> [!IMPORTANT]
> **AI disclosure:** this project was built with heavy use of AI coding assistants (mainly OpenAI Codex).
> Most of the code, scripts and documentation were generated or rewritten by AI from my instructions,
> then built, run and checked by me. See [AI assistance](#ai-assistance) below for details.
> It is not an official Archipelago project and is not affiliated with or endorsed by the Archipelago team.

A Windows room grid and notes board for the Spicy Mycena 64 Super Mario 64 hack in Archipelago, with spoiler-safe discoveries and live Universal Tracker indicators.

## Run

Download the ZIP from [Releases](https://github.com/celalberq/Spicy64Tracker/releases), extract the **whole**
folder and open `Spicy64Tracker.exe`. Keep `runtime/` and `data/` with it.

Install Archipelago with Universal Tracker and the Spicy Mycena 64 APWorld. The offline board and notes work without them; live discoveries and logic need them plus access to your room. No room, player, password or progress is included; connect with your own room and slot.

## Saves

Your profile is kept in `%APPDATA%/ArchipelagoTrackerSuite/spicy`, so downloading a new version keeps it.
To make a fully independent copy, create an empty `portable.flag` beside the EXE **before starting it**;
that copy saves to `user-data/` instead.

## Build from source

Windows 10/11 x64, Python 3.11+ for the build scripts, and the Windows .NET Framework compiler
(built into Windows). No pip packages are needed.

```powershell
py -3 scripts/build.py
py -3 scripts/verify.py
```

## Project layout

```text
apps/spicy/src/      Windows Forms app
shared/native/       dependency discovery and profile storage
shared/runtime/      Universal Tracker bridge and Spicy board logic
data/spicy/          room catalog, room map and app icon
scripts/             build, verification, source packaging
tests/               logic, rendering and packaging tests
```

## AI assistance

In keeping with the Archipelago community's expectation that AI use is disclosed:

- **What AI did:** AI coding assistants (mainly OpenAI Codex) wrote most of the code (the Windows Forms app, the shared runtime, the Universal Tracker bridge, build scripts and tests)
  and most of the documentation, working from my instructions and feedback.
- **What I did:** chose the features, tested the app against my own Archipelago games, reported bugs
  back, and decided what to keep. I am not claiming to have hand-written this code.
- **What was verified:** see [Validation](docs/VALIDATION.md). Builds and offline tests pass; live
  room sync is not fully tested yet.

Treat it as an unofficial preview. Please report problems here, not to the Archipelago or
APWorld developers.

## Related trackers

This tracker used to be part of the Archipelago Tracker Suite. Its sister apps now have their own repositories:

- [ArchipelagoTracker](https://github.com/celalberq/ArchipelagoTracker): multi-game dashboard with room checks, item feed and Universal Tracker logic
- [TTYDCooking](https://github.com/celalberq/TTYDCooking): Paper Mario: The Thousand-Year Door cooking checklist

## Status and license

Preview release **0.1.2-preview**. See [Validation](docs/VALIDATION.md) for what was tested.

Code is under the [MIT License](LICENSE.txt). Third-party components keep their own terms; see [Third-party notices](THIRD_PARTY_NOTICES.md) and [Licensing](docs/LICENSING.md).
