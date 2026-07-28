# ==============================================================================
# Dockerfile (CPU)
# ==============================================================================

# Build stage
FROM python:3.12-slim as builder

WORKDIR /build

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip wheel --no-cache-dir --no-deps --wheel-dir /build/wheels -r requirements.txt

# Final stage
FROM python:3.12-slim

WORKDIR /app

# Install system dependencies for OpenCV and MediaPipe
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Install Python packages from wheels
COPY --from=builder /build/wheels /wheels
RUN pip install --no-cache /wheels/*

# Copy application code
COPY app/ ./app/
COPY scripts/ ./scripts/
COPY configs/ ./configs/
COPY pyproject.toml .

# Create necessary directories
RUN mkdir -p logs weights datasets exports reports

# Environment variables
ENV PYTHONPATH=/app
ENV VBIP_ENV=production
ENV VBIP_GPU__DEVICE=cpu

# Expose API port
EXPOSE 8000

CMD ["python", "-m", "scripts.run_api"]
