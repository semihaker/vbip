FROM python:3.11-slim

# Sistem bağımlılıkları (OpenCV vb. için gereklidir)
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Python bağımlılıklarını kopyala ve yükle
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Proje dosyalarını kopyala
COPY . .

# CLI için varsayılan Entrypoint ayarla (Gelişmiş kullanım)
# API'yi başlatmak için: docker run -p 8000:8000 vbip run --api
ENTRYPOINT ["python", "-m", "vbip.app.cli"]
CMD ["run", "--api"]
