import os

FORMULA = (
    'Swap only [PRODUCT]+[FINISH]: "Studio e-commerce photo of [PRODUCT], '
    "[FINISH], centered at 70% of square frame; LIGHT: softbox 45° "
    "upper-left, right reflector, soft base shadow; BACKGROUND: seamless "
    "matte white, no horizon/props; ANGLE: eye-level 15° three-quarter, "
    "label/detail to camera; LENS: 85mm f/8, sharp front-to-back; STYLE: "
    "true-color hero shot, faint reflection, no hands/added text/watermark.\""
)

EXAMPLE = (
    'EXAMPLE: "Studio photo of a brass-and-walnut fountain pen, walnut '
    "finish, centered at 70% of square frame; softbox 45° upper-left, "
    "right reflector, soft base shadow; seamless matte white, no "
    "horizon/props; eye-level 15° three-quarter, gold nib and clip to camera; "
    "85mm f/8, sharp front-to-back; true-color hero shot, faint "
    'reflection, no hands/added text/watermark."'
)


def build_entry():
    entry = FORMULA + "\n" + EXAMPLE
    if not 1 <= len(entry) <= 780:
        raise ValueError("entry must be 1-780 characters")
    if len(entry.split()) >= 120:
        raise ValueError("entry must stay under 120 words")
    for slot in ("LIGHT:", "BACKGROUND:", "ANGLE:", "LENS:", "STYLE:"):
        if slot not in entry:
            raise ValueError("missing photographic slot: " + slot)
    return entry


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
