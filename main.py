import sys
from pathlib import Path
from PIL import Image

EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".webp"}

def images_to_pdf(folder, output="output.pdf"):
    files = sorted(
        p for p in Path(folder).iterdir()
        if p.suffix.lower() in EXTENSIONS
    )
    if not files:
        print("No images found.")
        return

    # PDF needs RGB, so convert everything (handles PNG transparency etc.)
    images = [Image.open(f).convert("RGB") for f in files]
    images[0].save(output, save_all=True, append_images=images[1:])
    print(f"Created {output} with {len(images)} pages.")

if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    output = sys.argv[2] if len(sys.argv) > 2 else "output.pdf"
    images_to_pdf(folder, output)