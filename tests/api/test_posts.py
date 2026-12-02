import pytest

from utils.metodos_http import (
    obtener_publicacion,
    crear_publicacion,
    eliminar_publicacion
)
from utils.data_loader import cargar_datos
from utils.logger import logger


@pytest.mark.api
def test_obtener_publicacion():
    """Verifica la obtencion de una publicacion existente."""

    logger.info("Iniciando prueba GET de publicacion existente")

    datos_esperados = cargar_datos("posts.json")["publicacion_existente"]

    logger.info(f"Enviando GET /posts/{datos_esperados['id']}")

    respuesta = obtener_publicacion(datos_esperados["id"])

    logger.info(f"Codigo de estado recibido: {respuesta.status_code}")
    logger.info(f"Tiempo de respuesta: {respuesta.elapsed.total_seconds():.3f} s")

    # Validar codigo de estado
    assert respuesta.status_code == 200

    datos = respuesta.json()

    logger.info(f"Respuesta obtenida: {datos}")

    # Validar estructura y tipos de datos
    logger.info("Validando estructura y tipos de datos")

    assert isinstance(datos, dict)
    assert isinstance(datos["id"], int)
    assert isinstance(datos["userId"], int)
    assert isinstance(datos["title"], str)
    assert isinstance(datos["body"], str)

    # Validar contenido
    logger.info("Validando contenido de la publicacion")

    assert datos["id"] == datos_esperados["id"]
    assert datos["userId"] == datos_esperados["userId"]
    assert datos["title"] == datos_esperados["title"]
    assert datos["body"] != ""

    logger.info("Prueba GET completada correctamente")


@pytest.mark.api
def test_crear_publicacion():
    """Verifica la creacion de una nueva publicacion."""

    logger.info("Iniciando prueba POST")

    datos_enviados = cargar_datos("posts.json")["nueva_publicacion"]

    logger.info("Enviando POST /posts")
    logger.info(f"Datos enviados: {datos_enviados}")

    respuesta = crear_publicacion(datos_enviados)

    logger.info(f"Codigo de estado recibido: {respuesta.status_code}")
    logger.info(f"Tiempo de respuesta: {respuesta.elapsed.total_seconds():.3f} s")

    # Validar codigo de estado
    assert respuesta.status_code == 201

    datos = respuesta.json()

    logger.info(f"Respuesta obtenida: {datos}")

    # Validar estructura y tipos de datos
    logger.info("Validando estructura y tipos de datos")

    assert isinstance(datos, dict)
    assert isinstance(datos["id"], int)
    assert isinstance(datos["userId"], int)
    assert isinstance(datos["title"], str)
    assert isinstance(datos["body"], str)

    # Validar contenido
    logger.info("Validando contenido de la publicacion creada")

    assert datos["id"] > 0
    assert datos["userId"] == datos_enviados["userId"]
    assert datos["title"] == datos_enviados["title"]
    assert datos["body"] == datos_enviados["body"]

    logger.info("Prueba POST completada correctamente")


@pytest.mark.api
def test_eliminar_publicacion():
    """Verifica la eliminacion de una publicacion existente."""

    logger.info("Iniciando prueba DELETE")

    datos_esperados = cargar_datos("posts.json")["publicacion_existente"]

    logger.info(f"Enviando DELETE /posts/{datos_esperados['id']}")

    respuesta = eliminar_publicacion(datos_esperados["id"])

    logger.info(f"Codigo de estado recibido: {respuesta.status_code}")
    logger.info(f"Tiempo de respuesta: {respuesta.elapsed.total_seconds():.3f} s")

    # Validar codigo de estado
    assert respuesta.status_code == 200

    datos = respuesta.json()

    logger.info(f"Respuesta obtenida: {datos}")

    # Validar estructura y contenido
    logger.info("Validando estructura y contenido de la respuesta")

    assert isinstance(datos, dict)
    assert datos == {}

    logger.info("Prueba DELETE completada correctamente")


@pytest.mark.api
def test_obtener_publicacion_inexistente():
    """Verifica la respuesta ante una publicacion inexistente."""

    logger.info("Iniciando prueba GET de publicacion inexistente")

    logger.info("Enviando GET /posts/99999")

    respuesta = obtener_publicacion(99999)

    logger.info(f"Codigo de estado recibido: {respuesta.status_code}")
    logger.info(f"Tiempo de respuesta: {respuesta.elapsed.total_seconds():.3f} s")

    # Validar codigo de estado
    assert respuesta.status_code == 404

    datos = respuesta.json()

    logger.info(f"Respuesta obtenida: {datos}")

    # Validar estructura y contenido
    logger.info("Validando estructura y contenido de la respuesta")

    assert isinstance(datos, dict)
    assert datos == {}

    logger.info("Prueba GET negativa completada correctamente")
