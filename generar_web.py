import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime

# Puedes cambiar o agregar enlaces RSS de Google News aquí
FUENTES = {
    "Nicaragua y Centroamérica": "https://google.com",
    "Tecnología y Ciberseguridad": "https://google.com",
    "Tendencias Mundiales": "https://google.com"
}

html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Resumen 5:00 AM</title>
    <style>
        body {{ font-family: -apple-system, sans-serif; background: #121212; color: #e0e0e0; max-width: 600px; margin: auto; padding: 16px; }}
        h1 {{ font-size: 1.4rem; color: #ffffff; border-bottom: 1px solid #333; padding-bottom: 8px; }}
        h2 {{ font-size: 1.1rem; color: #4da6ff; margin-top: 24px; }}
        .card {{ background: #1e1e1e; padding: 14px; border-radius: 10px; margin-bottom: 10px; }}
        a {{ color: #ffffff; text-decoration: none; font-weight: 500; display: block; line-height: 1.4; }}
        .fecha {{ font-size: 0.8rem; color: #888; margin-bottom: 16px; }}
    </style>
</head>
<body>
    <h1>☕ Tendencias del Día</h1>
    <div class="fecha">Actualizado: {datetime.now().strftime('%d/%m/%Y')}</div>
"""

for categoria, url in FUENTES.items():
    html += f"<h2>{categoria}</h2>"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    xml_data = urllib.request.urlopen(req).read()
    root = ET.fromstring(xml_data)
    
    for item in root.findall('./channel/item')[:5]: # Toma las 5 principales por categoría
        titulo = item.find('title').text
        enlace = item.find('link').text
        html += f'<div class="card"><a href="{enlace}" target="_blank">{titulo}</a></div>\n'

html += "</body></html>"

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
