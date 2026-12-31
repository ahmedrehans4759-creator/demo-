# Matrix Compute Lab API
NVIDIA CUDA learning inspiration with a real NumPy CPU matrix multiplication implementation.

Run: `uvicorn app:app --app-dir projects/05-matrix-compute --reload`. POST `/multiply` with `{"a":[[1,2],[3,4]],"b":[[5,6],[7,8]]}`.
Includes matrix shape validation and a 64×64 size limit. NumPy runs on CPU here; CUDA is not enabled or claimed.
