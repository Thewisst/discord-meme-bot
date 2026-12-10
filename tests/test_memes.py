import pytest

from memes import MemeError, parse_meme


def test_url_valida():
    payload = {"url": "https://i.redd.it/abc.jpeg", "nsfw": False}
    assert parse_meme(payload) == "https://i.redd.it/abc.jpeg"


def test_descarta_nsfw():
    with pytest.raises(MemeError, match="NSFW"):
        parse_meme({"url": "https://i.redd.it/abc.jpeg", "nsfw": True})


@pytest.mark.parametrize(
    "payload",
    [{}, {"url": None}, {"url": 123}, {"url": "javascript:alert(1)"}],
)
def test_url_invalida(payload):
    with pytest.raises(MemeError):
        parse_meme(payload)
