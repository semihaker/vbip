<p align="center">
  <a href="#-vbip--video-behavior-intelligence-platform">🇬🇧 English</a> | 
  <a href="#-vbip--video-davranış-istihbarat-platformu">🇹🇷 Türkçe</a>
</p>

---

# 🛡️ VBIP — Video Behavior Intelligence Platform

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/FastAPI-0.110+-009688.svg" alt="FastAPI">
  <img src="https://img.shields.io/badge/Vision-YOLO%20%7C%20ByteTrack%20%7C%20MediaPipe-ff69b4.svg" alt="Vision Engine">
  <img src="https://img.shields.io/badge/MLOps-MLflow%20%7C%20DVC-orange.svg" alt="MLOps">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
</p>

**VBIP (Video Behavior Intelligence Platform)** is an enterprise-grade, domain-independent real-time video analytics, behavioral anomaly detection, and dynamic risk-scoring framework. 

Designed with a **hot-loadable plugin architecture**, VBIP decouples core computer vision pipelines from domain-specific business logic. It seamlessly scales across retail surveillance, industrial safety, hospital patient monitoring, security/anti-theft systems, and custom smart-city deployments without modifying the core engine.

---

## 🔥 Key Features

- **🧩 Domain-Independent Core & Plugin Architecture**
  - Core system processes only universal primitives (`Video`, `Frame`, `Track`, `Zone`, `Event`, `Feature`).
  - Domain-specific rules, zones, and risk weights are encapsulated within isolated plugins (`retail`, `factory`, `hospital`, `security`, etc.) loaded dynamically at runtime.

- **👁️ Multi-Stage Vision Engine**
  - **Detection:** Optimized YOLOv8/v10/v11 integration with hardware acceleration (CUDA/MPS/CPU).
  - **Multi-Object Tracking (MOT):** Persistent trajectory tracking and identity management via ByteTrack and DeepSORT.
  - **3D Pose & Keypoint Estimation:** Skeletal biomechanical extraction using MediaPipe and YOLO-Pose for complex physical interaction analysis.

- **⚡ Real-Time Event & Behavioral Rule Engine**
  - Spatial-temporal polygon zone evaluation (entry/exit thresholds, loitering, intrusion).
  - Biomechanical DSL evaluator detecting anomalies (e.g., fall detection, sudden velocity spikes, suspicious interactions).
  - **Dynamic Risk Scoring:** Aggregates multi-modal behavioral features against centralized risk weights to generate real-time threat scores.

- **📊 Production-Ready & MLOps Integrated**
  - **REST & WebSockets:** FastAPI backend streaming live frame metadata, bounding boxes, and high-risk alerts.
  - **Data Lineage:** Built-in MLflow and DVC hooks for dataset hashing, model versioning, and experiment tracking.
  - **Multi-Format Reporting:** Automated generation of executive summaries in HTML, Markdown, and JSON event streams.

---

## 🏗️ System Architecture

    [ Live Video / RTSP / Video Files ]
                    │
                    ▼
    ┌────────────────────────────────────────┐
    │ 1. Frame Processing & Feature Store    │
    └───────────────────┬────────────────────┘
                        │ (FrameContainer Stream)
                        ▼
    ┌────────────────────────────────────────┐
    │ 2. Vision Engine Core                  │
    │    ├── Detection (YOLO)                │
    │    ├── Tracking (ByteTrack)            │
    │    └── Pose Estimation (MediaPipe)     │
    └───────────────────┬────────────────────┘
                        │ (Enriched TrackResults)
                        ▼
    ┌────────────────────────────────────────┐
    │ 3. Event Engine & Rule Analytics       │
    │    ├── Spatial Zone Evaluator          │
    │    ├── Behavioral DSL Engine           │
    │    └── Real-time Risk Scoring          │
    └───────────────────┬────────────────────┘
                        │ (Triggered Domain Events)
                        ▼
    ┌────────────────────────────────────────┐
    │ 4. Domain Plugin Dispatcher            │
    │    └── [Retail] | [Security] | [Custom]│
    └───────────────────┬────────────────────┘
                        │
                        ▼
    [ FastAPI REST / WebSockets / Reports ]

## 📁 Directory Structure

    vbip/
    ├── app/                  # FastAPI REST APIs, WebSocket streamers, and CLI suite
    ├── configs/              # Environment configs, YAML schemas, and logging setup
    ├── datasets/             # Automated dataset discovery & ingestion connectors
    ├── feature_store/        # In-memory fast key-value store & Pydantic entity schemas
    ├── pipelines/            # Ingestion, validation, and frame normalization pipelines
    ├── platform/             # Thread-safe Event, Feature, and Domain Registries
    ├── plugins/              # Isolated domain plugins (retail, factory, hospital, etc.)
    ├── tests/                # Unit, integration, and mock video streaming test suites
    ├── Dockerfile            # Multi-stage production container configuration
    └── requirements.txt      # Core dependencies

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10+
- Git & Git LFS
- CUDA Toolkit (Optional, recommended for GPU acceleration)

### 2. Installation
Clone the repository and set up a virtual environment:

    git clone https://github.com/semihaker/vbip.git
    cd vbip
    
    # Create and activate virtual environment
    python -m venv venv
    
    # On Windows:
    .\venv\Scripts\activate
    # On Linux/macOS:
    source venv/bin/activate
    
    # Install dependencies
    pip install --upgrade pip
    pip install -r requirements.txt

### 3. Running the Platform via CLI
VBIP comes with a powerful CLI built on typer:

    # List all registered domain plugins
    vbip plugin list
    
    # Enable specific plugins for your deployment
    vbip plugin enable security retail
    
    # Run the live analytics pipeline on a video source
    vbip run --source path/to/video.mp4 --plugin security --device cuda
    
    # Generate an HTML summary report of detected events
    vbip report generate --format html --output ./reports/summary.html

### 4. Starting the API & Dashboard Server
Launch the REST API and live WebSocket server:

    uvicorn vbip.app.main:app --host 0.0.0.0 --port 8000 --reload

Navigate to http://localhost:8000/docs for the interactive Swagger API documentation.

## 🤝 Contributing
Contributions are welcome! Please ensure that all domain-specific features are implemented as standalone plugins inside `vbip/plugins/` rather than modifying core primitives.

## 📄 License
This project is licensed under the MIT License. See the LICENSE file for details.

---
---

# 🛡️ VBIP — Video Davranış İstihbarat Platformu

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python Versiyonu">
  <img src="https://img.shields.io/badge/FastAPI-0.110+-009688.svg" alt="FastAPI">
  <img src="https://img.shields.io/badge/Görsel%20Motor-YOLO%20%7C%20ByteTrack%20%7C%20MediaPipe-ff69b4.svg" alt="Vision Engine">
  <img src="https://img.shields.io/badge/MLOps-MLflow%20%7C%20DVC-orange.svg" alt="MLOps">
  <img src="https://img.shields.io/badge/Lisans-MIT-green.svg" alt="Lisans">
</p>

**VBIP (Video Davranış İstihbarat Platformu)**; kurumsal ölçekli, alan bağımsız (domain-independent) çalışan gerçek zamanlı video analitik, davranışsal anomali tespiti ve dinamik risk skorlama altyapısıdır.

**Sıcak yüklenebilir eklenti mimarisi (Hot-loadable Plugin Architecture)** ile tasarlanan VBIP, temel bilgisayarlı görü (computer vision) boru hatlarını iş mantığından tamamen ayırır. Bu sayede platform; çekirdek motor kodlarına dokunulmadan perakende mağaza takibi, fabrikalarda iş güvenliği, hastanelerde hasta izleme, güvenlik/hırsızlık önleme sistemleri ve akıllı şehir projelerine anında entegre edilebilir.

---

## 🔥 Temel Özellikler

- **🧩 Alan Bağımsız Çekirdek ve Eklenti Mimarisi**
  - Çekirdek sistem yalnızca evrensel nesneleri (`Video`, `Frame`, `Track`, `Zone`, `Event`, `Feature`) tanır ve işler.
  - Sektöre özel kurallar, izlenen bölgeler ve risk ağırlıkları; çalışma anında dinamik olarak yüklenen yalıtılmış eklentilerde (`retail`, `factory`, `hospital`, `security` vb.) barındırılır.

- **👁️ Çok Aşamalı Görsel Motor (Vision Engine)**
  - **Nesne Tespiti (Detection):** Donanım hızlandırma (CUDA/MPS/CPU) destekli optimize edilmiş YOLOv8/v10/v11 entegrasyonu.
  - **Çoklu Nesne Takibi (MOT):** ByteTrack ve DeepSORT algoritmaları ile kareler arası kesintisiz kimlik ve rota takibi.
  - **3D İskelet ve Duruş Analizi:** Karmaşık fiziksel etkileşimlerin analizi için MediaPipe ve YOLO-Pose tabanlı biyomekanik iskelet çıkarımı.

- **⚡ Gerçek Zamanlı Olay ve Davranış Kural Motoru**
  - Mekansal-zamansal poligon bölge değerlendirmesi (giriş/çıkış eşikleri, şüpheli bekleme/loitering, ihlal tespiti).
  - Anormal davranışları (düşme tespiti, ani hızlanma/koşma, şüpheli fiziksel etkileşimler) algılayan biyomekanik DSL kural motoru.
  - **Dinamik Risk Skorlama:** Toplanan çok katmanlı davranışsal öznitelikleri merkezi risk ağırlıklarıyla hesaplayarak anlık tehdit skoru oluşturma.

- **📊 Üretim Ortamına Hazır ve MLOps Entegrasyonlu**
  - **REST & WebSockets:** FastAPI arka planı üzerinden canlı kare verisi, takip koordinatları ve yüksek riskli alarm yayınları.
  - **Veri Soykütüğü (Lineage):** Veri seti karmalarını, model versiyonlarını ve deneyleri izlemek için gömülü MLflow ve DVC kancaları.
  - **Çok Formatlı Raporlama:** HTML, Markdown ve JSON formatlarında otomatik yönetici özet raporları ve olay akış kayıtları üretimi.

---

## 🏗️ Sistem Mimarisi

    [ Canlı Video / RTSP / Video Dosyaları ]
                    │
                    ▼
    ┌────────────────────────────────────────┐
    │ 1. Kare İşleme ve Öznitelik Deposu     │
    └───────────────────┬────────────────────┘
                        │ (FrameContainer Akışı)
                        ▼
    ┌────────────────────────────────────────┐
    │ 2. Görsel Motor Çekirdeği              │
    │    ├── Nesne Tespiti (YOLO)            │
    │    ├── Rota Takibi (ByteTrack)         │
    │    └── İskelet Analizi (MediaPipe)     │
    └───────────────────┬────────────────────┘
                        │ (Zenginleştirilmiş Rota Verisi)
                        ▼
    ┌────────────────────────────────────────┐
    │ 3. Olay Motoru ve Davranış Analitiği   │
    │    ├── Mekansal Bölge Değerlendirici   │
    │    ├── Davranışsal DSL Motoru          │
    │    └── Gerçek Zamanlı Risk Skorlama    │
    └───────────────────┬────────────────────┘
                        │ (Tetiklenen Sektörel Olaylar)
                        ▼
    ┌────────────────────────────────────────┐
    │ 4. Eklenti Dağıtıcı (Plugin Dispatcher)│
    │    └── [Perakende]| [Güvenlik] |[Özel] │
    └───────────────────┬────────────────────┘
                        │
                        ▼
    [ FastAPI REST / WebSockets / Raporlar ]

## 📁 Dizin Yapısı

    vbip/
    ├── app/                  # FastAPI REST API'leri, WebSocket sunucusu ve CLI aracı
    ├── configs/              # Ortam yapılandırmaları, YAML şemaları ve log ayarları
    ├── datasets/             # Otomatik veri seti keşif ve indirme bağlayıcıları
    ├── feature_store/        # Bellek içi hızlı anahtar-değer deposu ve Pydantic şemaları
    ├── pipelines/            # Veri alımı, doğrulama ve kare normalizasyon boru hatları
    ├── platform/             # Thread-safe Olay, Öznitelik ve Eklenti Kayıt Üniteleri (Registry)
    ├── plugins/              # İzole sektörel eklentiler (retail, factory, hospital vb.)
    ├── tests/                # Birim, entegrasyon ve sahte (mock) video akış testleri
    ├── Dockerfile            # Çok aşamalı üretim (production) konteyner yapılandırması
    └── requirements.txt      # Temel bağımlılıklar

## 🚀 Hızlı Başlangıç

### 1. Gereksinimler
- Python 3.10+
- Git & Git LFS
- CUDA Toolkit (İsteğe bağlı; GPU hızlandırması için önerilir)

### 2. Kurulum
Repoyu bilgisayarınıza klonlayın ve sanal ortamı hazırlayın:

    git clone https://github.com/semihaker/vbip.git
    cd vbip
    
    # Sanal ortam oluşturma ve aktifleştirme
    python -m venv venv
    
    # Windows için:
    .\venv\Scripts\activate
    # Linux/macOS için:
    source venv/bin/activate
    
    # Bağımlılıkları yükleme
    pip install --upgrade pip
    pip install -r requirements.txt

### 3. Komut Satırı (CLI) ile Çalıştırma
VBIP, typer tabanlı güçlü bir komut satırı aracıyla birlikte gelir:

    # Sistemde kayıtlı tüm sektörel eklentileri listele
    vbip plugin list
    
    # Proje için gerekli eklentileri aktif et
    vbip plugin enable security retail
    
    # Bir video kaynağı üzerinde canlı analitik boru hattını başlat
    vbip run --source path/to/video.mp4 --plugin security --device cuda
    
    # Tespit edilen olayların HTML özet raporunu oluştur
    vbip report generate --format html --output ./reports/summary.html

### 4. API ve Kontrol Paneli Sunucusunu Başlatma
REST API ve canlı WebSocket sunucusunu başlatmak için:

    uvicorn vbip.app.main:app --host 0.0.0.0 --port 8000 --reload

İnteraktif Swagger API dokümantasyonuna ulaşmak için tarayıcınızdan http://localhost:8000/docs adresine gidebilirsiniz.

## 🤝 Katkıda Bulunma
Katkılarınızı bekliyoruz! Lütfen sektörel veya yeni davranışsal özellikleri çekirdek mimariyi değiştirmek yerine `vbip/plugins/` altında bağımsız bir eklenti olarak geliştirmeye özen gösterin.

## 📄 Lisans
Bu proje MIT Lisansı ile lisanslanmıştır. Detaylar için LICENSE dosyasını inceleyebilirsiniz.
