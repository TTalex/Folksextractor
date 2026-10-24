from pathlib import Path
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse

from extractor import extract
from schema import SCHEMAS

app = FastAPI(title="Food product extractor")

ALLOWED = {"image/jpeg", "image/png", "image/webp", "image/heic", "image/heif"}
MAX_IMAGES = 10


@app.get("/", include_in_schema=False)
async def index():
    return FileResponse(Path(__file__).parent / "index.html")


@app.post("/extract")
async def extract_endpoint(files: list[UploadFile] = File(...)):
    if not 1 <= len(files) <= MAX_IMAGES:
        raise HTTPException(400, f"Send between 1 and {MAX_IMAGES} images.")
    images = []
    for f in files:
        if f.content_type not in ALLOWED:
            raise HTTPException(415, f"Unsupported type: {f.content_type}")
        images.append((await f.read(), f.content_type))
    try:
        data, thoughts = await extract(images, SCHEMAS["canned_tomatoes"])
        return {"data": data, "thoughts": thoughts}
    except Exception as e:  # narrow this once you know the failure modes
        raise HTTPException(502, f"Extraction failed: {e}")
