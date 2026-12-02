import requests


URL_BASE = "https://jsonplaceholder.typicode.com"


def obtener_publicacion(id_publicacion):
    """Obtiene una publicacion por su identificador."""

    return requests.get(
        f"{URL_BASE}/posts/{id_publicacion}",
        timeout=10
    )


def crear_publicacion(datos):
    """Envia los datos de una nueva publicacion."""

    return requests.post(
        f"{URL_BASE}/posts",
        json=datos,
        timeout=10
    )


def eliminar_publicacion(id_publicacion):
    """Elimina una publicacion por su identificador."""

    return requests.delete(
        f"{URL_BASE}/posts/{id_publicacion}",
        timeout=10
    )
