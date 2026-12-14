import os

ENTRY = (
    "FORMULA: '[PRODUCT, material, color, size] centered on [BACKGROUND: seamless "
    "white/grey], [LIGHT: softbox 45° left, fill card right, 5500K], "
    "shot [ANGLE: 30° above, straight-on], [LENS: 85mm, f/8, 60cm away], "
    "[STYLE: clean e-commerce, true color, sharp label], square 1:1, fills "
    "80% frame, soft shadow, detailed. Negative: no hands, props, "
    "text, watermark, glare, blur, distorted logo.' EXAMPLE: 'Matte black "
    "350ml steel bottle centered on seamless light-grey, softbox 45° "
    "left, fill card right, 5500K, shot 30° above, 85mm f/8 at 60cm, clean "
    "e-commerce, true color, sharp label, square 1:1, fills 80% frame, soft "
    "shadow. Negative: no hands, props, text, watermark, glare, blur.' Check: label "
    "readable, edges clean, color matches the real product; regenerate if logo warps."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
