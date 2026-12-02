import json
from pathlib import Path


def cargar_datos(nombre_archivo):
    """Carga los datos de prueba desde un archivo JSON."""

    ruta = Path(__file__).resolve().parent.parent / "data" / nombre_archivo

    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)
