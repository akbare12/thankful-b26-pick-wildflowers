import os

# Deterministic: the same fixed thank-you text is written on every run.
# Standard library only; no network, no randomness, no external files.
# Revisi 27 Nov 12:3x WIB (gate koordinator): pembuka diganti total
# (metafora menimbang bentrok b18) dan penutup diganti ("quiet light"
# bentrok citra cahaya b17/b18) — bagian tengah tidak diubah.

TEXT = (
    "Thank you. No one has stopped to say it all day. I stopped at the "
    "roadside and picked a small bunch "
    "of wildflowers, white and gold, still damp with dew, and set them in "
    "a glass of water on your desk. Look at them when the lines blur. "
    "When I am gone, they will still be opening, petal by petal, while "
    "the room grows quiet around them."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
