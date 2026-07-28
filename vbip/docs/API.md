# REST API Reference

The platform exposes a fully documented OpenAPI (Swagger) interface.

When the server is running, visit:
- **Swagger UI**: `http://localhost:8000/api/docs`
- **ReDoc**: `http://localhost:8000/api/redoc`

## Authentication
All endpoints require the `X-API-Key` header.
- **Header**: `X-API-Key`
- **Default Value**: `changeme-generate-a-secure-key` (configurable in `config.yaml` or `.env`)

---

## 1. Health & Readiness (`/api/v1`)

### `GET /health`
Returns the basic health status of the API server.

**Response (200 OK):**
```json
{
  "status": "healthy",
  "version": "0.1.0",
  "timestamp": "2024-03-20T10:00:00Z",
  "uptime_seconds": 3600.5
}
```

### `GET /ready`
Returns `true` if the AI models are loaded and the pipeline is ready.

---

## 2. Video Pipeline (`/api/v1/video`)

### `GET /status`
Get the current pipeline status and FPS.

### `POST /start`
Start processing a new video source.

**Body:**
```json
{
  "source": "rtsp://camera1.local/stream",
  "width": 1920,
  "height": 1080
}
```

### `POST /stop`
Stop the pipeline gracefully.

### `POST /pause` / `POST /resume`
Temporarily pause or resume processing without tearing down the models.

---

## 3. Analytics (`/api/v1/analytics`)

### `GET /summary`
Returns aggregate statistics for the dashboard.

**Response (200 OK):**
```json
{
  "total_frames_processed": 15000,
  "total_events": 45,
  "active_tracks": 12,
  "avg_fps": 31.5,
  "risk_distribution": {
    "Normal": 10,
    "Low Risk": 2,
    "Medium Risk": 0,
    "High Risk": 0
  }
}
```

---

## 4. Risk Assessment (`/api/v1/risk`)

### `GET /current`
Get the latest risk assessments for all currently active tracks.

### `GET /track/{track_id}`
Get the historical risk assessment for a specific track ID.

### `GET /history`
Query historical risk assessments with pagination and filters.
