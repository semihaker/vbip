# Installation Guide

## Prerequisites
- Python 3.12+
- Git
- (Optional but recommended) NVIDIA GPU with CUDA 12.1+

## 1. Local Development Setup (Windows / Ubuntu)

### Create Virtual Environment
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Ubuntu
source .venv/bin/activate
```

### Install Dependencies
For development and testing:
```bash
pip install -r requirements-dev.txt
```

### Install GPU Support (Optional)
If you have an NVIDIA GPU, install the ONNX Runtime GPU package and PyTorch CUDA:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
pip install onnxruntime-gpu
```

### Configuration
1. Copy `.env.example` to `.env`.
2. Edit `.env` to match your environment (especially `VBIP_DATABASE__URL` and `VBIP_VIDEO__SOURCE`).

### Initialize Database
```bash
python -m scripts.setup_db
```

## 2. Docker Setup

The easiest way to run the platform in production is via Docker Compose.

### Build and Start (CPU)
```bash
docker-compose up -d --build
```

### Build and Start (GPU)
Ensure you have the [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html) installed.
```bash
docker-compose -f docker-compose.yml -f docker-compose.gpu.yml up -d --build
```

### Viewing Logs
```bash
docker-compose logs -f pipeline
```
