import os

ENTRY = """FORMULA: Studio e-commerce photo of [PRODUCT, material + color], centered and filling 80% of frame, [ANGLE: 45-degree three-quarter / straight front], seamless [BACKGROUND color] backdrop, [LIGHTING: softbox / window] diffused light from upper-left, gentle shadow, [LENS: 85mm] at f/8, tack-sharp texture, true-to-life color, clean premium minimal style, square crop, no text, hands, props or reflections.
EXAMPLE: Studio e-commerce photo of a matte black ceramic mug, centered and filling 80% of frame, 45-degree three-quarter angle, seamless warm-white backdrop, softbox diffused light from upper-left, gentle shadow, 85mm lens at f/8, tack-sharp texture, true-to-life color, clean premium minimal style, square crop, no text, hands, props or reflections.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
