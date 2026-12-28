# FM / Chiptune Synth Patch Lab Lite (MIT)

Open-source **2-operator FM patch validator & preset inspector** (`fmsynth-patch-1` JSON schema, Python 3.9+ stdlib only).
Zero external dependencies, zero generative AI audio, zero hardware/software trademarks.

<p align="center">
  <strong><a href="https://p054007089.itch.io/fm-chiptune-synth-patch-lab" target="_blank" rel="noopener">&#9654; Try Free Browser Synth &amp; 16-Step Sequencer on itch.io</a></strong>
  &nbsp;&middot;&nbsp;
  <a href="https://p054007089.itch.io/fm-chiptune-synth-patch-lab" target="_blank" rel="noopener">Pro Studio (24 Presets + 4-Op FM + WAV Loop) — $5.99 (Reg. $7.99)</a>
</p>

## Included

* `fm_lite.py` — CLI validator (`presets`, `validate`) for 2-op `fmsynth-patch-1` patches
* `presets/` — 6 original CC0 2-operator patches (`fm_bass_punch`, `pulse_lead`, `coin_ping`, `ui_tick`, `lantern_bell`, `retro_pulse_loop`)
* `tests/test_lite.py` — stdlib `unittest` suite

## Usage

```
python3 fm_lite.py presets
python3 fm_lite.py validate presets/fm_bass_punch.json
```

Exit codes: `0` valid, `1` validation error, `2` usage / input error.

## Try the Browser Tool & Pro Edition

* **Free Browser Synth (6 presets, playable keyboard & 16-step sequencer)**: play & tweak 2-op patches offline
* **Pro Studio (24 presets, 4-op FM synthesis, 16-bit WAV & seamless 8-bar loop export, batch CLI & Godot 4 `.import` helper)**: [Try Free in Browser & Get Pro — $5.99 on itch.io (Reg. $7.99)](https://p054007089.itch.io/fm-chiptune-synth-patch-lab)

## Honest scope

* Lite validates 2-operator `fmsynth-patch-1` JSON patches only (`2op_serial`, `2op_parallel`). 4-operator FM synthesis and WAV rendering are in Pro.
* Pure Python 3.9+ standard library; no third-party packages.
* AI coding and writing assistants were used during authoring.

Run tests anytime: `python3 -m unittest discover -s tests -v`

Presets (presets/*.json) are original deterministic mathematical patches released under CC0 1.0 Universal. Zero generative AI audio and zero third-party hardware/software trademarks were used.
