"""Images to PDF - a small Flask web app.

Pick a folder of images in the browser, reorder or remove pages,
and download a single PDF. Conversion is done with Pillow.
"""
import io
from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_file
from PIL import Image, ImageOps
from werkzeug.utils import secure_filename

EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".tif", ".webp"}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 500 * 1024 * 1024  # 500 MB per request


def load_as_rgb(file_storage):
    """Open an uploaded image as RGB. PDF needs RGB, so flatten transparency
    onto white and respect the camera's EXIF rotation."""
    img = ImageOps.exif_transpose(Image.open(file_storage.stream))
    if img.mode in ("RGBA", "LA", "P"):
        rgba = img.convert("RGBA")
        flat = Image.new("RGB", rgba.size, "white")
        flat.paste(rgba, mask=rgba.getchannel("A"))
        return flat
    return img.convert("RGB")


@app.get("/")
def index():
    accept = ",".join(sorted(EXTENSIONS))
    return render_template("index.html", accept=accept)


@app.post("/convert")
def convert():
    uploads = [
        f for f in request.files.getlist("images")
        if Path(f.filename or "").suffix.lower() in EXTENSIONS
    ]
    if not uploads:
        return jsonify(error="No supported images were received."), 400

    images, skipped = [], []
    for f in uploads:  # keep the order the browser sent
        try:
            images.append(load_as_rgb(f))
        except Exception:
            skipped.append(f.filename)

    if not images:
        return jsonify(error="None of the files could be read as images."), 400

    buffer = io.BytesIO()
    images[0].save(buffer, format="PDF", save_all=True, append_images=images[1:])
    buffer.seek(0)

    name = secure_filename(request.form.get("name", "")) or "output"
    if not name.lower().endswith(".pdf"):
        name += ".pdf"

    response = send_file(
        buffer, mimetype="application/pdf", as_attachment=True, download_name=name
    )
    response.headers["X-Page-Count"] = str(len(images))
    response.headers["X-Skipped"] = str(len(skipped))
    return response


@app.errorhandler(413)
def too_large(_):
    return jsonify(error="That's more than 500 MB. Try a smaller folder."), 413


if __name__ == "__main__":
    app.run(debug=True, port=5000)