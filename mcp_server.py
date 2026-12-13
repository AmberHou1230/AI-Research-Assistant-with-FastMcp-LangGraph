"""FastMCP tools for local research notes."""
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("research-notes")
WORKSPACE = Path(__file__).resolve().parent / "research_notes"


def note_path(filename: str) -> Path:
    """Resolve a plain text note name inside the dedicated notes directory."""
    if not filename or Path(filename).name != filename or Path(filename).suffix != ".txt":
        raise ValueError("Use a plain .txt filename such as research_notes.txt.")
    path = WORKSPACE / filename
    if WORKSPACE.is_symlink() or path.is_symlink():
        raise ValueError("Symbolic links are unsupported.")
    return path


@mcp.tool()
def read_file(file_path: str) -> str:
    """Read a saved research note by its .txt filename."""
    return note_path(file_path).read_text(encoding="utf-8")


@mcp.tool()
def write_file(file_path: str, content: str) -> str:
    """Create a new research note. Choose a new filename for each note."""
    path = note_path(file_path)
    WORKSPACE.mkdir(exist_ok=True)
    with path.open("x", encoding="utf-8") as handle:
        handle.write(content)
    return f"Saved {path.name}"


@mcp.tool()
def list_directory() -> list[str]:
    """List the saved research notes."""
    if WORKSPACE.is_symlink():
        raise ValueError("Symbolic links are unsupported.")
    return sorted(path.name for path in WORKSPACE.glob("*.txt")
                  if path.is_file() and not path.is_symlink())


if __name__ == "__main__":
    mcp.run(transport="stdio")
