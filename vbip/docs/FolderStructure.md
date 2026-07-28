# Folder Structure

The project strictly follows a standard modular Python layout.

```text
vbip/
├── app/                        # Application source code
│   ├── api/                    # FastAPI routes, dependencies, and middleware
│   ├── analytics/              # Aggregation of pipeline metrics
│   ├── behavior/               # Rule-based behavior analysis engine
│   ├── config/                 # (Empty init) Root for config loading logic
│   ├── core/                   # Interfaces, Settings, Exceptions, Constants, DI Container
│   ├── dashboard/              # Streamlit dashboard application
│   ├── database/               # SQLAlchemy engine, sessions, and migrations
│   ├── events/                 # Internal pub/sub event bus
│   ├── hands/                  # MediaPipe Hand detection wrappers
│   ├── models/
│   │   ├── db/                 # SQLAlchemy ORM models (Event, RiskScore, Session)
│   │   └── domain/             # Pure dataclasses (Frame, Track, Pose, Risk)
│   ├── pipelines/              # QueueManager, FrameProcessor, and multi-threading orchestrator
│   ├── pose/                   # MediaPipe Pose estimation wrappers
│   ├── repositories/           # Database access layer (Repository Pattern)
│   ├── risk/                   # Risk scoring engine mapping behaviors to risk levels
│   ├── services/               # Application services orchestrating domain logic
│   ├── tracking/               # DeepSORT multi-object tracking wrappers
│   └── utils/                  # Shared utilities (GPU management, logging, video decoding)
├── configs/                    # YAML configuration files
├── datasets/                   # Local dataset storage (ignored in git)
├── docker/                     # Dockerfiles and docker-compose configurations
├── docs/                       # Project documentation (Markdown)
├── exports/                    # Exported reports (CSV/PDF)
├── logs/                       # Rotating application logs
├── notebooks/                  # Jupyter notebooks for experimentation
├── reports/                    # Generated analysis reports
├── scripts/                    # Entry point scripts (run_api, run_pipeline, setup_db)
├── tests/                      # Pytest suite
│   ├── integration/            # API and Database integration tests
│   └── unit/                   # Unit tests for individual components
└── weights/                    # Pre-trained model weights (.pt, .onnx)
```
