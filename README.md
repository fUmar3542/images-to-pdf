# Images to PDF

A small web app that turns a folder of images into a single PDF. It's the
web version of the original `main.py` command-line script.

## Features

- Choose a whole folder (or drag and drop a folder or files onto the page)
- Thumbnail preview of every page, sorted by file name (natural order: `img2` comes before `img10`)
- Drag pages to reorder, or remove any you don't want
- Choose the name of the PDF
- Handles PNG transparency (flattened onto white) and photo rotation (EXIF)
- Supported formats: JPG, JPEG, PNG, BMP, GIF, TIFF, WebP

## Requirements

- Python 3.9 or newer

## Setup

```bash
# 1. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Open <http://127.0.0.1:5000> in your browser.

## How to use

1. Click **Choose folder** and select the folder with your images. Your browser
   may ask you to confirm that the site can upload the files. They are sent
   only to the server you are running.
2. Check the page order. Drag thumbnails to reorder, or click **×** to remove one.
3. Enter a file name and click **Create PDF**. The download starts automatically.

## Project structure

```
images-to-pdf/
├── app.py              # Flask server and conversion logic (Pillow)
├── templates/
│   └── index.html      # The whole UI (HTML, CSS, JavaScript)
├── requirements.txt
└── README.md
```

## Notes

- The upload limit is 500 MB per request. Change `MAX_CONTENT_LENGTH` in `app.py` to adjust it.
- Files are converted in memory. Nothing is saved on the server.
- Folder selection uses the `webkitdirectory` attribute, which works in Chrome,
  Edge, Firefox and Safari. Browsers on phones and tablets may not support it;
  use the drag-and-drop area or select files there instead.
- The built-in Flask server is for local use. To host it for others, run it with a
  production server such as `gunicorn app:app`.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| "No supported images found" | The folder has no files with a supported extension. |
| "No preview" on a thumbnail | The browser can't preview that format (often TIFF). It still converts fine. |
| "More than 500 MB" | Convert fewer images at a time, or raise `MAX_CONTENT_LENGTH`. |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` in the same environment you start the app from. |