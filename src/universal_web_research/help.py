"""Help chat: picks the manual section that matches a question. No AI, no network."""

import re
import unicodedata
from functools import lru_cache
from pathlib import Path

from pydantic import BaseModel, Field

MANUAL = Path(__file__).resolve().parent / "web" / "manual.md"
STOPWORDS = frozenset(
    [
        "que",
        "como",
        "cual",
        "para",
        "con",
        "por",
        "los",
        "las",
        "del",
        "una",
        "uno",
        "este",
        "esta",
        "esto",
        "hay",
        "puedo",
        "hago",
        "se",
        "de",
        "la",
        "el",
        "en",
        "mi",
        "tu",
        "es",
        "lo",
        "un",
        "al",
        "si",
        "no",
        "me",
        "le",
    ]
)
FALLBACK = (
    "No tengo una respuesta para eso. Solo explico cómo usar este buscador; "
    "para buscar en la web usa el cuadro de arriba."
)


class HelpRequest(BaseModel):
    question: str = Field(min_length=1, max_length=300)


class HelpResponse(BaseModel):
    title: str | None
    answer: str
    suggestions: list[str]


class Section(BaseModel):
    title: str
    answer: str
    words: frozenset[str]


def _words(text: str) -> frozenset[str]:
    plain = unicodedata.normalize("NFD", text.lower()).encode("ascii", "ignore").decode()
    return frozenset(re.findall(r"[a-z0-9]{2,}", plain)) - STOPWORDS


@lru_cache
def sections() -> tuple[Section, ...]:
    found = []
    for block in MANUAL.read_text(encoding="utf-8").split("\n## ")[1:]:
        title, _, body = block.partition("\n")
        keys = re.search(r"<!-- claves:(.*?)-->", body, re.DOTALL)
        answer = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL).strip()
        words = _words(f"{title} {keys.group(1) if keys else ''}")
        found.append(Section(title=title.strip(), answer=answer, words=words))
    return tuple(found)


def answer(question: str) -> HelpResponse:
    asked = _words(question)
    ranked = sorted(sections(), key=lambda s: len(asked & s.words), reverse=True)
    matches = [s for s in ranked if asked & s.words]
    if not matches:
        return HelpResponse(
            title=None, answer=FALLBACK, suggestions=[s.title for s in sections()[:4]]
        )
    return HelpResponse(
        title=matches[0].title,
        answer=matches[0].answer,
        suggestions=[s.title for s in matches[1:4]],
    )
