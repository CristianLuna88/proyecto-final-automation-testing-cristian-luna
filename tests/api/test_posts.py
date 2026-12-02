import pytest

from utils.metodos_http import (
    obtener_publicacion,
    crear_publicacion,
    eliminar_publicacion
)
from utils.data_loader import cargar_datos


@pytest.mark.api
def test_obtener_publicacion():
    """Verifica la obtencion de una publicacion existente."""

    datos_esperados = cargar_datos("posts.json")["publicacion_existente"]

    respuesta = obtener_publicacion(datos_esperados["id"])

    # Validar codigo de estado
    assert respuesta.status_code == 200

    datos = respuesta.json()

    # Validar estructura y tipos de datos
    assert isinstance(datos, dict)
    assert isinstance(datos["id"], int)
    assert isinstance(datos["userId"], int)
    assert isinstance(datos["title"], str)
    assert isinstance(datos["body"], str)

    # Validar contenido de la respuesta
    assert datos["id"] == datos_esperados["id"]
    assert datos["userId"] == datos_esperados["userId"]
    assert datos["title"] == datos_esperados["title"]
    assert datos["body"] != ""

@pytest.mark.api
def test_crear_publicacion():
    """Verifica la creacion de una nueva publicacion."""

    datos_enviados = cargar_datos("posts.json")["nueva_publicacion"]

    respuesta = crear_publicacion(datos_enviados)

    # Validar codigo de estado
    assert respuesta.status_code == 201

    datos = respuesta.json()

    # Validar estructura y tipos de datos
    assert isinstance(datos, dict)
    assert isinstance(datos["id"], int)
    assert isinstance(datos["userId"], int)
    assert isinstance(datos["title"], str)
    assert isinstance(datos["body"], str)

    # Validar contenido de la respuesta
    assert datos["id"] > 0
    assert datos["userId"] == datos_enviados["userId"]
    assert datos["title"] == datos_enviados["title"]
    assert datos["body"] == datos_enviados["body"]

@pytest.mark.api
def test_eliminar_publicacion():
    """Verifica la eliminacion de una publicacion existente."""

    datos_esperados = cargar_datos("posts.json")["publicacion_existente"]

    respuesta = eliminar_publicacion(datos_esperados["id"])

    # Validar codigo de estado
    assert respuesta.status_code == 200

    datos = respuesta.json()

    # Validar estructura y contenido
    assert isinstance(datos, dict)
    assert datos == {}

@pytest.mark.api
def test_obtener_publicacion_inexistente():
    """Verifica la respuesta ante una publicacion inexistente."""

    respuesta = obtener_publicacion(99999)

    # Validar codigo de estado
    assert respuesta.status_code == 404

    datos = respuesta.json()

    # Validar estructura y contenido
    assert isinstance(datos, dict)
    assert datos == {}
