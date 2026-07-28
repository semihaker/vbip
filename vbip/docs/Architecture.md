# Architecture Overview

The AI Retail Behavior Analysis Platform follows a strict **4-Layer Clean Architecture** to ensure maintainability, testability, and separation of concerns.

## 1. Domain Layer (`app/models/domain`)
Contains pure data structures (dataclasses) representing the core concepts:
- `FrameData`, `DetectionResult`, `TrackResult`, `PoseResult`, `HandResult`, `BehaviorEvent`, `RiskAssessment`.
- No dependencies on databases, frameworks, or AI libraries.

## 2. Application Layer (`app/core/interfaces`, `app/services`)
Defines the business rules and orchestrates the workflow.
- **Interfaces (ABCs)**: Define contracts for every module (e.g., `IDetector`, `IRiskEngine`).
- **Services**: Implement the business logic by coordinating the interfaces. They handle error recovery, caching, and logging.
- **Event Bus**: In-memory pub/sub for decoupling components (e.g., Risk Engine subscribes to Behavior Events).

## 3. Infrastructure Layer (`app/database`, `app/repositories`, `app/tracking`, etc.)
Provides concrete implementations of the interfaces defined in the Application Layer.
- **AI Modules**: DeepSORT tracker, MediaPipe pose/hands, YOLOv8 detector.
- **Database**: SQLAlchemy ORM models (`app/models/db`), Engine, and Repository implementations.
- **Utilities**: GPU management, Video decoding, Loguru setup.

## 4. Presentation Layer (`app/api`, `app/dashboard`, `scripts`)
The entry points into the system.
- **FastAPI**: REST API with Pydantic validation, dependencies, and middleware.
- **Streamlit**: Real-time visual dashboard.
- **CLI Scripts**: Entry points for starting the API, dashboard, or standalone pipeline.

---

## The Video Pipeline Threading Model

To achieve real-time 1080p @ 30 FPS processing, the pipeline utilizes a concurrent, queue-based architecture:

```mermaid
graph TD
    V[Video Reader Thread] -->|FrameQueue| I[Inference Thread]
    I -->|DetectionQueue| T[Tracking Thread]
    T -->|TrackingQueue| B[Behavior & Risk Thread]
    B -->|RiskQueue| D[Database Thread]
```

- **Thread-safe Queues**: Controlled by `QueueManager` to prevent unbounded memory growth.
- **GPU Inference**: Batched where possible, using a single dedicated thread to maximize utilization and avoid context switching overhead.
