"""Load images from folders, not from long strings in app.py."""
import base64
import mimetypes
import re
from pathlib import Path
from functools import lru_cache

PROJECT = Path(__file__).resolve().parent
CARD_FOLDER = PROJECT / "cards"

@lru_cache(maxsize=128)
def image_url(path):
    """Convert a local picture for use as an HTML/CSS background."""
    mime = mimetypes.guess_type(str(path))[0] or "image/png"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"

def load_card_images():
    """Read eight different pictures in filename order."""
    files = sorted((p for p in CARD_FOLDER.glob("*")
                    if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}),
                   key=lambda p: p.name.lower())
    return [image_url(p) for p in files[:8]]

def artwork_url(filename):
    return image_url(PROJECT / "artwork" / filename)

def resolve_artwork(text):
    return re.sub(r"ARTWORK_FILE:([a-zA-Z0-9_.-]+)",
                  lambda match: artwork_url(match.group(1)), text)

def load_theme(filename):
    return resolve_artwork((PROJECT / "theme" / filename).read_text(encoding="utf-8"))
