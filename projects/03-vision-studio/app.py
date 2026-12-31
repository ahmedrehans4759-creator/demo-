"""Local image transformation API. Uploads are processed in memory, not persisted."""
from io import BytesIO
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import Response
from PIL import Image, ImageOps, ImageEnhance, UnidentifiedImageError

app = FastAPI(title="Vision Studio API", version="1.0.0")
MAX_BYTES = 8 * 1024 * 1024
ALLOWED = {"grayscale", "sepia", "invert", "contrast"}

@app.get("/health")
def health():
    return {"status":"ok","max_upload_bytes":MAX_BYTES}

@app.post("/transform/{operation}")
async def transform(operation: str, file: UploadFile = File(...)):
    if operation not in ALLOWED:
        raise HTTPException(400, f"Choose one of: {', '.join(sorted(ALLOWED))}")
    data = await file.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "Image exceeds the 8 MB demo limit.")
    try:
        image = Image.open(BytesIO(data)).convert("RGB")
    except (UnidentifiedImageError, OSError):
        raise HTTPException(415, "Upload a valid image file.")
    if image.width * image.height > 20_000_000:
        raise HTTPException(413, "Image dimensions exceed the demo limit.")
    if operation == "grayscale":
        image = ImageOps.grayscale(image).convert("RGB")
    elif operation == "sepia":
        gray = ImageOps.grayscale(image)
        image = ImageOps.colorize(gray, "#302016", "#f4dfb5")
    elif operation == "invert":
        image = ImageOps.invert(image)
    elif operation == "contrast":
        image = ImageEnhance.Contrast(image).enhance(1.7)
    output = BytesIO()
    image.save(output, format="PNG")
    return Response(output.getvalue(), media_type="image/png",
                    headers={"Content-Disposition": "attachment; filename=vision-result.png"})
