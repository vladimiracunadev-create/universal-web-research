from universal_web_research.models import ExtractedDocument


class ExtractiveSynthesizer:
    """Deterministic default synthesizer.

    This intentionally avoids pretending that an LLM exists.
    Replace behind the same interface when a model adapter is added.
    """

    def synthesize(self, query: str, docs: list[ExtractedDocument]) -> str:
        if not docs:
            return (
                "No fue posible reunir evidencia web suficiente. "
                "Configura al menos un proveedor de búsqueda o amplía la consulta."
            )

        lines = [f"Investigación para: {query}", ""]
        for index, doc in enumerate(docs[:5], start=1):
            excerpt = " ".join(doc.text.split())[:500]
            if not excerpt:
                excerpt = "(sin contenido extraíble)"
            mark = " (solo resumen del buscador)" if doc.evidence == "snippet" else ""
            lines.append(f"[{index}] {doc.title}{mark}: {excerpt}")
            lines.append(f"    {doc.url}")
        lines.append("")
        lines.append(
            "Esta síntesis base es extractiva. Para una respuesta narrativa avanzada, "
            "conecta un adaptador LLM conservando estas fuentes como evidencia."
        )
        return "\n".join(lines)
