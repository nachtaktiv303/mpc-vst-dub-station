# Classic line (1.2.x): the original skin and engine, now with a Gen2 build

The SDK port (Akai's MPC Plugin SDK, 1.1.0) lives on the branch `sdk-port`; it was never published. This line keeps the original
open-mpc wrapper build and look and adds an aarch64 build for Gen2 (`targets` in `vst/vst.json`).

- Source: tag `dub-station-vst-v1.0.2` plus: Gen2 target, version 1.2, vendor `nachtaktiv303` everywhere (the old "Lukas" was a
  leftover), release workflow, screenshots.
- Skin changes since 1.0.2: tab `AIR / MOD` is now `AMB / PHA`; headings say what each section acts on (REVERB; TAPE "colours everything wet
  (direct, echoes, reverb; the dry signal stays clean)"; PHASER "on the echoes only, the reverb stays clean"; art/sub_*.svg); Q-Link pages follow the
  screen rows in control order, SYNC first (`vst/skin_post.py`). Delay B's SYNC has no Q-Link (16 slots).
- Why those headings: in `src/engine.cpp` drive, warble and degrade colour the source that feeds both the delay and the reverb send
  (the dry path stays clean); the phaser runs on the summed echoes only.
- Wrapper: `nachtaktiv303/mpc-vst-plugins`, branch `classic-wrapper-fix` = open-mpc `10ffa294` plus one commit that reports the
  value a Q-Link nudge settled on back to the host (option and whole-number params; Panic and both SYNC switches included).
  Pin = `d976bbbfc191c0bd701f7130f615f72c2923b6dc` (`.github/workflows/release.yml`); push that branch before running the workflow.
- Gen2: checked on an MPC Live III (MPC OS 3.10.1) with a local aarch64 build (zig, no Docker) of the 1.0.2 sources. The art edits
  (REVERB, sub-headings, tab name) were first painted onto the 1.0.2 skin images and verified on the device; in the source they are
  SVG/layout changes that only the CI render will show. Compare the dry-run preview with `screenshots/` before releasing.
- Stop the MPC program before replacing a loaded `.so` on the device (overwriting it in place crashes MPC with SIGBUS).
