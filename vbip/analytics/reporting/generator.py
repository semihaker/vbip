"""
Çoklu format destekli (HTML, Markdown, JSON) rapor oluşturucu.

Geçmiş olaylardan ve risk analizlerinden özet tabloları ve istatistikleri üretir.
Jinja2 bağımlılığından kaçınmak için string formatlama kullanır.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from loguru import logger


class ReportGenerator:
    """Platform verilerini farklı formatlarda dışa aktaran sınıf."""

    def __init__(self, output_dir: str = "reports") -> None:
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        logger.debug(f"ReportGenerator başlatıldı. Çıktı dizini: {self.output_dir}")

    def generate_json(self, data: List[Dict[str, Any]], filename: str = "report.json") -> Path:
        """JSON formatında rapor üretir."""
        out_path = self.output_dir / filename
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        logger.info(f"JSON raporu oluşturuldu: {out_path}")
        return out_path

    def generate_markdown(self, data: List[Dict[str, Any]], filename: str = "report.md") -> Path:
        """Markdown formatında tablo raporu üretir."""
        out_path = self.output_dir / filename
        
        md_content = "# VBIP Analitik Raporu\n\n"
        md_content += "| Olay ID | Hedef (Track) | Zaman Damgası | Güven (Confidence) |\n"
        md_content += "|---------|---------------|---------------|--------------------|\n"
        
        for item in data:
            md_content += f"| {item.get('event_id', '-')} | {item.get('track_id', '-')} | {item.get('timestamp', '-')} | {item.get('confidence', '-')} |\n"
            
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(md_content)
            
        logger.info(f"Markdown raporu oluşturuldu: {out_path}")
        return out_path

    def generate_html(self, data: List[Dict[str, Any]], filename: str = "report.html") -> Path:
        """HTML formatında basit tablo raporu üretir."""
        out_path = self.output_dir / filename
        
        html_content = """
        <!DOCTYPE html>
        <html lang="tr">
        <head>
            <meta charset="UTF-8">
            <title>VBIP Analitik Raporu</title>
            <style>
                body { font-family: Arial, sans-serif; padding: 20px; }
                table { border-collapse: collapse; width: 100%; }
                th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
                th { background-color: #f2f2f2; }
            </style>
        </head>
        <body>
            <h2>VBIP Analitik Raporu</h2>
            <table>
                <tr>
                    <th>Olay ID</th>
                    <th>Hedef (Track)</th>
                    <th>Zaman Damgası</th>
                    <th>Güven (Confidence)</th>
                </tr>
        """
        
        for item in data:
            html_content += f"""
                <tr>
                    <td>{item.get('event_id', '-')}</td>
                    <td>{item.get('track_id', '-')}</td>
                    <td>{item.get('timestamp', '-')}</td>
                    <td>{item.get('confidence', '-')}</td>
                </tr>
            """
            
        html_content += """
            </table>
        </body>
        </html>
        """
        
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html_content)
            
        logger.info(f"HTML raporu oluşturuldu: {out_path}")
        return out_path
