import logging
from pathlib import Path


# Directorio donde se almacenaran los logs
ruta_logs = Path(__file__).resolve().parent.parent / "logs"
ruta_logs.mkdir(exist_ok=True)

# Configuracion del logger
logger = logging.getLogger("automation_testing")
logger.setLevel(logging.INFO)

# Configuracion del archivo de logs
handler = logging.FileHandler(
    ruta_logs / "suite.log",
    encoding="utf-8"
)

# Formato de los mensajes
formato = logging.Formatter(
    "%(asctime)s %(levelname)s %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

handler.setFormatter(formato)
logger.addHandler(handler)
