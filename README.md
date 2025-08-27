# Qwen2-72B on Ascend 910B

This project provides a minimal FastAPI service skeleton for deploying the **Qwen2-72B fp16** model on Huawei Ascend 910B hardware. It exposes HTTP endpoints backed by MindIE or other Ascend runtime services.

## Features
- `/health` endpoint probes the backend service.
- `/chat` endpoint generates text via MindIE (mocked by default).
- Dockerfile and Makefile for easy development and deployment.

## Development
1. Install dependencies:
   ```bash
   make install
   ```
2. Start the server:
   ```bash
   make dev
   ```
   The API will be available at `http://localhost:8080`.

## Testing
Run the test suite with:
```bash
make test
```

## Docker
Build and run the image:
```bash
docker build -t qwen-ascend .
docker run -p 8080:8080 qwen-ascend
```

The provided Dockerfile uses a generic Python base image. For real Ascend 910B deployment, replace it with an Ascend-enabled image (e.g., one including CANN and MindSpore or Ascend PyTorch runtimes).
