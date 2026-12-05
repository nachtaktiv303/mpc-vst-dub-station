# Dub Station

**Your one-stop effect plugin for dub techno. Not a clone, every bit its own.**

A native insert effect for standalone Akai MPC and Force devices (MPC OS 3.10.1 or later, Gen1 and Gen2), built from scratch
for one job: turning any sound into deep, dubby, cavernous space. Dual tape delay, a huge modulated
reverb, tape grit, an ambience bed and a panic kill, with touchscreen pages and Q-Links.
Version **1.1.0**, built with Akai's [MPC Plugin SDK](https://github.com/inmusic-software/mpc-plugin-builder-sdk).


## Features

- **Dual tape-delay engine** — two fully independent delay lines, each with free or tempo-synced time,
  feedback up to self-oscillation, stereo width (ping-pong + a touch of Haas) and its own level.
- **Two distinct delay voices** — Delay A has a resonant DJ-style filter in its feedback; Delay B a
  bipolar tilt filter plus a built-in flanger, so the two lines never sound the same.
- **Huge modulated reverb** — a lush, cavernous algorithm (Airwindows Galactic) with size, amount,
  damping, hi-pass and drift (vibrato/shimmer), from tight rooms to near-infinite space.
- **Tape & grit** — drive/saturation, warble (wow & flutter) and a vintage-sampler degrade.
- **Ambience bed** — a filtered noise layer (tone + motion) and vinyl crackle breathing under the mix,
  even between hits.
- **Phaser** on the echoes, **ducking** to keep the dry signal clear, a global **mix**, and a **Panic**
  button that instantly flushes every delay/reverb/feedback tail.
- **Space-Echo–inspired interface**, three pages, full Q-Link mapping.

## Install

Needs **MPC OS 3.10.1 or later**, with **Preferences > Enhancements (Beta) > Enable Enhancements** and
**External Plugin Support** switched on.

1. Download the zip from the [latest release](../../releases/latest) and unzip it.
2. Copy the folder `nachtaktiv303 - VST - Dub Station` into a folder named exactly `VST2 Plugins` at the root
   of a USB stick, SD card or the internal drive.
3. The effect appears under **External Plugins** when you add an insert to a track.

One folder serves every MPC: it holds a 32-bit build (MPC X, Live, Live II, One, Key, Force) and a 64-bit
build (MPC Live III, XL and later). The MPC Sample runs it as a Knob FX (Mix, Level A, Feedback; with SHIFT:
Reverb, Drive, Noise). Insert effects receive no MIDI on MPC OS.

Delay A and B each have a Sync switch: *Free* uses the Time knob, *Sync* uses the Division knob (tempo from
the host). **Panic** flushes every delay, reverb and feedback tail the moment you switch it on; switch it off
again to re-arm it.

Coming from 1.0 or older (community install into `MPC.settings`): projects saved with those versions do not
load into 1.1, because the parameters were reorganised.

## Build it yourself

```sh
git clone --recursive https://github.com/nachtaktiv303/mpc-vst-dub-station
cd mpc-vst-dub-station
python3 vendor/mpc-plugin-builder-sdk/tools/build.py .
```

The build downloads the Zig cross compiler on first use and writes `build/nachtaktiv303 - VST - Dub Station/`.

## Credits & licensing

Everything here is MIT-licensed and free to redistribute. The DSP reuses:

- **Airwindows Galactic** reverb — MIT, © Chris Johnson / Airwindows.
- **CHOMPI TAPE 2.0** firmware DSP (delay line, filter, warble) — MIT, © CHOMPI Club / Chase Bliss.
- **DaisySP** utilities — MIT, © Electrosmith.

The dub-techno voicing, the second delay line, the modulation, ambience, panic and the UI are original.
See `src/VENDORED.md` and the per-folder `LICENSE` / `THIRD_PARTY.md` notices for the full attribution.
