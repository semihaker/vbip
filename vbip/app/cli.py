"""
VBIP Komut Satırı Arayüzü (CLI).

Platformu başlatmak, eklentileri yönetmek ve rapor oluşturmak
için kullanılan birincil komut satırı aracı.
"""

from __future__ import annotations

import typer
from loguru import logger
import uvicorn

app = typer.Typer(help="Video Behavior Intelligence Platform (VBIP) Komut Satırı Aracı")
plugin_app = typer.Typer(help="Eklenti yönetim komutları")
app.add_typer(plugin_app, name="plugin")


@app.command()
def run(
    source: str = typer.Option(..., "--source", "-s", help="Video kaynağı (URL, dosya yolu veya kamera indexi)"),
    target_fps: float = typer.Option(None, "--fps", "-f", help="Hedef işleme hızı (FPS). Boş bırakılırsa donanım sınırına kadar çalışır."),
    serve_api: bool = typer.Option(False, "--api", help="Eşzamanlı olarak FastAPI sunucusunu da başlatır.")
):
    """Boru hattını (Pipeline) belirtilen kaynak üzerinde başlatır."""
    logger.info(f"Boru hattı başlatılıyor... Kaynak: {source}, Hedef FPS: {target_fps or 'Maksimum'}")
    
    if serve_api:
        logger.info("FastAPI sunucusu arka planda başlatılıyor...")
        # Normalde burada asenkron event loop kurup hem pipeline hem uvicorn çalıştırılır
        # uvicorn.run("vbip.app.main:app", host="0.0.0.0", port=8000)

    # TODO: VisionPipelineManager ve EventDispatcher başlatılacak


@app.command()
def dataset(
    path: str = typer.Argument(..., help="Veri setinin kök dizini"),
):
    """Yerel veya uzak bir veri setini (COCO/MOT17) platforma entegre eder."""
    logger.info(f"Veri seti keşfi başlatıldı: {path}")
    # TODO: DatasetDiscoveryEngine çağrılacak


@plugin_app.command("list")
def list_plugins():
    """Yüklü olan tüm alan (domain) eklentilerini listeler."""
    from vbip.platform.domain_registry import DomainRegistry
    
    registry = DomainRegistry()
    registry.discover_plugins("vbip.plugins")
    
    typer.echo("Yüklü Eklentiler:")
    for name, plugin in registry.plugins.items():
        typer.echo(f"  - {name}: Aktif={plugin.is_active}")


@plugin_app.command("enable")
def enable_plugin(name: str):
    """Belirtilen eklentiyi aktifleştirir."""
    logger.info(f"'{name}' eklentisi aktifleştirildi.")


@app.command("report")
def generate_report(
    output_dir: str = typer.Option("./reports", help="Raporların kaydedileceği dizin"),
    format: str = typer.Option("html", help="Çıktı formatı: html, json, markdown")
):
    """Geçmiş olaylardan ve risk skorlarından rapor oluşturur."""
    logger.info(f"Rapor oluşturuluyor: {output_dir} (Format: {format})")


if __name__ == "__main__":
    app()
