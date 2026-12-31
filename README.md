# Engineering Lab — Rehan Ahmed

Six original, browser-based engineering demos inspired by open-source ideas and developer ecosystems from Google, Microsoft and NVIDIA. This is an independent educational portfolio, not an official product or an endorsement by those companies.

## Live demo
After GitHub Pages is enabled and the deployment workflow succeeds, the site will be available at:
https://ahmedrehans4759-creator.github.io/demo-/

## Projects

1. **Federated Learning Lab** — synthetic client updates and simple average aggregation. Demonstrates the high-level idea of federated learning; it does not provide formal privacy guarantees.
2. **Knowledge Search** — a small keyword-ranked retrieval workbench over a local sample knowledge base. It is not an embedding model, vector database or LLM/RAG backend.
3. **Vision Studio** — upload an image and apply browser-side visual filters; export the result locally. No image is uploaded.
4. **ML Experiment Tracker** — add model runs and compare accuracy/training-time metrics in the current browser session. No backend persistence.
5. **Matrix Compute Lab** — multiply two 2×2 matrices and show the arithmetic operation count. Computation runs on the browser CPU; no CUDA/GPU execution is claimed.
6. **Cloud Cost Optimizer** — estimate costs from editable illustrative rates. Rates are examples, not official cloud-provider prices.

## Tech stack
- Semantic HTML, CSS Grid/Flexbox and vanilla JavaScript
- Browser APIs: File input, Canvas, Blob download and Performance timer
- No framework, external dependency, API key or server required

## Run locally
Open `index.html` in a modern browser. All six demos work client-side.

## Deploy with GitHub Pages
1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. The included workflow deploys the static site on pushes to `main`.
4. Check the **Actions** tab for the Pages deployment result.

## Learning references
- Google TensorFlow: https://opensource.google/projects/tensorflow
- Google Research Federated Learning: https://github.com/google-research/federated
- Microsoft Azure Samples: https://github.com/Azure-Samples
- NVIDIA CUDA Library Samples: https://github.com/NVIDIA/CUDALibrarySamples
- NVIDIA CV-CUDA: https://developer.nvidia.com/cv-cuda

## Scope and limitations
These are portfolio prototypes intended for learning and demonstration. They do not include production authentication, persistent databases, hosted ML inference, cloud billing integration or enterprise security controls.

## License
MIT

## Advanced backend implementations

The `projects/` directory contains six independent FastAPI services:
- `01-federated-learning`: weighted update aggregation
- `02-knowledge-search`: keyword-ranked retrieval
- `03-vision-studio`: Pillow image transformations
- `04-ml-experiment-tracker`: SQLite experiment persistence
- `05-matrix-compute`: NumPy CPU matrix multiplication
- `06-cloud-cost-optimizer`: configurable cost estimation

Install shared dependencies with `pip install -r backend/requirements.txt`. Run an API from the repository root, for example:
```bash
uvicorn app:app --app-dir projects/01-federated-learning --reload
```
Then open `http://127.0.0.1:8000/docs`. Change the app directory to run another service.

Run the smoke tests with `pytest backend/test_smoke.py`. Each service is an educational prototype; the backend APIs are source-code deliverables and are not hosted by GitHub Pages. See each project README for endpoint examples, limitations and safety boundaries.
