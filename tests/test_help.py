import pytest

from universal_web_research.help import answer, sections


@pytest.mark.parametrize("section", sections(), ids=lambda s: s.title)
def test_each_manual_title_answers_itself(section) -> None:  # type: ignore[no-untyped-def]
    assert answer(section.title).title == section.title


@pytest.mark.parametrize(
    ("question", "expected"),
    [
        ("como apago el servidor", "inicio y detengo"),
        ("el puerto 8000 está ocupado", "cambio el puerto"),
        ("usan google?", "Usa Google"),
        ("me salió error 429", "HTTP 429"),
        ("no aparece nada", "No encuentro"),
    ],
)
def test_everyday_phrasing(question: str, expected: str) -> None:
    assert expected in (answer(question).title or "")


def test_unrelated_question_is_admitted() -> None:
    response = answer("capital de Francia")
    assert response.title is None
    assert response.suggestions
