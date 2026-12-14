import os

ENTRY = (
    'FORMULA (swap only [product+colour]): '
    '"Studio e-commerce photo of [PRODUCT+COLOUR], centred, 75% of frame, hero face '
    'to camera, on [BACKGROUND: seamless matte warm-white sweep], '
    '[LIGHTING: softbox 45° upper-left, bounce card right, soft contact shadow], '
    '[ANGLE: 45° three-quarter, lens at product-centre height], '
    '[LENS: 85mm, f/8, sharp front-to-back, no distortion], '
    '[STYLE: premium catalogue, true colour; no props, hands or text]."\n'
    'EXAMPLE: "Studio e-commerce photo of a matte sage ceramic mug, centred, 75% of '
    'frame, handle to camera, on a seamless matte warm-cream sweep, softbox 45° '
    'upper-left, bounce card right, soft contact shadow, 45° three-quarter at '
    'mug-centre height, 85mm f/8, sharp front-to-back, premium catalogue, true '
    'colour; no props, hands or text."'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
