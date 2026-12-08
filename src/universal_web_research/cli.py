import asyncio
import sys

import typer
import uvicorn

from universal_web_research.api.app import build_engine
from universal_web_research.models import ResearchDepth, ResearchRequest, SearchRequest

app = typer.Typer(help="Universal Web Research CLI", no_args_is_help=True)


def _utf8() -> None:
    # Windows consoles and pipes default to cp1252, which cannot print most web text.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


@app.command()
def search(
    query: str,
    max_results: int = 10,
    as_json: bool = typer.Option(False, "--json", help="Machine-readable output."),
) -> None:
    """Search the web and list ranked links (no page downloads)."""
    _utf8()
    request = SearchRequest(query=query, max_results=max_results)
    response = asyncio.run(build_engine().search(request))
    if as_json:
        typer.echo(response.model_dump_json(indent=2))
        return
    for number, item in enumerate(response.results, start=1):
        typer.echo(f"{number:>2}. {item.title}  [{item.provider}]\n    {item.url}")
        if item.snippet:
            typer.echo(f"    {item.snippet}")
    if not response.results:
        typer.echo("Sin resultados.")
    for warning in response.warnings:
        typer.echo(f"aviso: {warning}", err=True)


@app.command()
def research(
    query: str,
    depth: ResearchDepth = ResearchDepth.NORMAL,
    max_results: int = 12,
) -> None:
    """Search, download the pages and report the evidence as JSON."""
    _utf8()
    request = ResearchRequest(query=query, depth=depth, max_results=max_results)
    response = asyncio.run(build_engine().research(request))
    typer.echo(response.model_dump_json(indent=2))


@app.command()
def serve(host: str = "127.0.0.1", port: int = 8000) -> None:
    """Start the web interface and the API (local only by default)."""
    uvicorn.run("universal_web_research.api.app:app", host=host, port=port)


if __name__ == "__main__":
    app()
