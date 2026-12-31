import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, PropertyMock, patch

from main import PASTA, AyanamiBot, Sorteio


def test_nao_repete_ate_acabar(tmp_path):
    for nome in ("a.jpg", "b.PNG", "c.webp", "leia.txt"):
        (tmp_path / nome).write_bytes(b"x")
    sorteio = Sorteio(tmp_path)
    assert {sorteio.proxima().name for _ in range(3)} == {"a.jpg", "b.PNG", "c.webp"}
    assert sorteio.proxima() is not None


def test_pasta_vazia(tmp_path):
    assert Sorteio(tmp_path).proxima() is None


def test_imagens_do_projeto():
    assert Sorteio(PASTA).proxima().is_file()


def test_responde_so_quando_mencionado():
    async def cenario():
        eu = object()
        with patch.object(AyanamiBot, "user", new_callable=PropertyMock, return_value=eu):
            bot = AyanamiBot()
            for mencoes, robo, esperado in (([eu], False, 1), ([], False, 0), ([eu], True, 0)):
                msg = SimpleNamespace(author=SimpleNamespace(bot=robo), mentions=mencoes, reply=AsyncMock())
                await bot.on_message(msg)
                assert msg.reply.await_count == esperado
    asyncio.run(cenario())
