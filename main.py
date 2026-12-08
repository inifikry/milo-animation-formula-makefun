#!/usr/bin/env python3
"""Scene-Locked Milo Animation Formula.

Writes the formula to /output/entry.txt. Deterministic: same bytes every run.
"""

import os

ENTRY = """SCENE-LOCKED MILO FORMULA: Milo the Orange Cat and the Rain Lantern
LOCK (paste verbatim in every scene): Milo, small orange tabby, cream belly, big amber eyes, pink nose, short legs, red scarf; cel-shaded, soft outline, 3/4 view, 16:9.
TEMPLATE: [LOCK] + [Scene: place+action] + [Camera: shot+move] + [Light: teal rain, warm lantern glow] + [Sound: rain loop, lantern hum, soft piano, warm narrator], same order.
SCENES: 1 Rainy street, Milo under awning, wide shot. 2 Milo finds lantern, close-up, glow on. 3 Milo carries lantern home, tracking shot, puddle reflections. 4 Lantern lights door, medium shot, rain fades, hum swells.
WORKFLOW: 1 Character sheet: front/side/back refs. 2 Stills: Midjourney v6 --style raw --ar 16:9 --seed 42. 3 Motion: Runway Gen-4, camera lock, 24fps. 4 Edit: DaVinci Resolve, teal-orange grade, rain bed -6dB, hum 220Hz, piano -12dB. 5 QC: same cat, same glow #FFB347 every frame.
RULE: never reword the lock; if a shot drifts, regenerate with seed 42.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
