[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/inifikry/milo-animation-formula-makefun/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/inifikry/milo-animation-formula-makefun/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked Milo Formula

Formula animasi AI untuk cerita "Milo the Orange Cat and the Rain Lantern" yang
mengunci karakter, suara, dan kualitas visual di semua scene.

## Cara pakai

```sh
python3 main.py
```

Program menulis formula ke `/output/entry.txt` (deterministik, byte yang sama
di setiap run).

## Isi formula

- **LOCK**: deskripsi karakter Milo yang ditempel verbatim di setiap scene.
- **TEMPLATE**: urutan tetap prompt per scene (lock, scene, kamera, cahaya, suara).
- **SCENES**: penerapan scene-by-scene, dari jalanan hujan pertama sampai
  cahaya lentera.
- **WORKFLOW**: toolchain dan setting konkret (Midjourney v6, Runway Gen-4,
  DaVinci Resolve) plus QC.
- **RULE**: jangan pernah mengubah kata-kata lock; bila shot melenceng,
  regenerate dengan seed yang sama.
