# Vision Studio API
NVIDIA computer-vision ecosystem-inspired image transformation service using Pillow.

Run: `uvicorn app:app --app-dir projects/03-vision-studio --reload`. POST a multipart image to `/transform/grayscale`, `/transform/sepia`, `/transform/invert` or `/transform/contrast`. Swagger UI at `/docs`.
Images are processed in memory with upload and pixel-count limits. No GPU inference, object detection or CV-CUDA execution is included.
