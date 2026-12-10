"""Obtención y validación de memes desde meme-api.com."""

from __future__ import annotations

import httpx

API_URL = "https://meme-api.com/gimme"
TIMEOUT = 10.0


class MemeError(Exception):
    """Error esperado: la API falló o devolvió algo que no queremos publicar."""


def parse_meme(payload: dict) -> str:
    """Extrae la URL de la imagen y descarta contenido NSFW o inválido."""
    url = payload.get("url")
    if not isinstance(url, str) or not url.startswith(("https://", "http://")):
        raise MemeError("La API no devolvió una URL de imagen válida.")
    if payload.get("nsfw") is True:
        raise MemeError("El meme era NSFW, así que lo descarté.")
    return url


async def fetch_meme(
    client: httpx.AsyncClient | None = None, api_url: str = API_URL
) -> str:
    """Devuelve la URL de un meme. Reutiliza el cliente si se pasa uno."""
    own_client = client is None
    client = client or httpx.AsyncClient(timeout=TIMEOUT)
    try:
        response = await client.get(api_url)
        response.raise_for_status()
        return parse_meme(response.json())
    except httpx.HTTPError as exc:
        raise MemeError("No pude contactar la API de memes, intenta de nuevo.") from exc
    finally:
        if own_client:
            await client.aclose()
