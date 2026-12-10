# Bot de memes para Discord

Bot mínimo en Python: escribe `!meme` en un canal y responde con un meme aleatorio
obtenido de [meme-api.com](https://meme-api.com).

**Stack:** Python · discord.py · httpx

## Qué hace

- Comando `!meme` con **cooldown** de 5 segundos por usuario.
- Filtra memes **NSFW** y URLs que no sean `http(s)` antes de publicar.
- Si la API falla, responde con un mensaje claro en vez de romperse.
- Token fuera del código: se lee de una variable de entorno.

## Configuración

1. Crea una aplicación en el [Discord Developer Portal](https://discord.com/developers/applications)
   y añade un bot.
2. En **Bot**, activa el *Message Content Intent* (es un intent privilegiado).
3. Copia el token y guárdalo en un `.env`:

```bash
cp .env.example .env
# edita .env y pega tu token
```

4. Invita el bot a tu servidor con la URL de OAuth2 (scopes `bot`, permiso *Send Messages*).

## Ejecutar

Requiere [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run python bot.py
```

## Tests

```bash
uv run pytest
```

Las pruebas cubren la validación del JSON de la API: URL válida, descarte de
contenido NSFW y rechazo de URLs malformadas.

## Estructura

```
bot.py            eventos y comandos de Discord
memes.py          cliente de la API y validación
tests/            pruebas de la validación
```

## Nota de seguridad

El token del bot es una credencial: si se filtra, cualquiera puede controlar tu
bot. Nunca lo subas al repositorio (`.env` está en `.gitignore`). Si crees que se
filtró, regenéralo en el Developer Portal.

---

Hecho por Miguel Gómez · [@Thewisst](https://github.com/Thewisst)
