# AI Retail Behavior Analysis Platform

**Enterprise-grade behavioral risk scoring from retail surveillance video.**

> **IMPORTANT**: The system MUST NEVER classify anyone as a thief. The system MUST NEVER make legal conclusions. The system MUST ONLY estimate behavioral risk from observable events. Final decisions always belong to human operators.

## Features

- **Real-time Pipeline**: Highly concurrent, queue-based processing.
- **State-of-the-art AI**: YOLOv8 (Detection), DeepSORT (Tracking), MediaPipe (Pose/Hands).
- **Rule-based & ML Risk Engine**: Configurable behavioral rules mapping to neutral risk levels (Normal, Low, Medium, High).
- **Production Ready**: Full SOLID architecture, Repository Pattern, Dependency Injection, structured logging, and robust error handling.
- **Observability**: Streamlit dashboard and complete FastAPI REST API.

## Documentation

- [Architecture Guide](Architecture.md) - Deep dive into the 4-layer design.
- [Installation Guide](Installation.md) - Setup instructions for Windows, Ubuntu, and Docker (CPU/GPU).
- [Developer Guide](DeveloperGuide.md) - Coding standards, adding modules, and testing.
- [API Reference](API.md) - REST endpoints documentation.
- [Folder Structure](FolderStructure.md) - Project layout explained.

## Quick Start (Docker)

```bash
docker-compose build
docker-compose up -d
```

- API: http://localhost:8000/api/docs
- Dashboard: http://localhost:8501

## License
Proprietary
