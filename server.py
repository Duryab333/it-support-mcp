import json
from pathlib import Path
import re
from datetime import datetime
from mcp.server.fastmcp import FastMCP


DRAFTS_DIR = Path(__file__).parent / "drafts"
mcp = FastMCP("it-support-assistant")

TICKETS_FILE = Path(__file__).parent / "tickets.json"

def slugify(text: str) -> str:
    stug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return stug[:60] or "untitled"


def load_tickets() -> list[dict]:
    with open(TICKETS_FILE, encoding="utf-8") as f:
        return json.load(f)

@mcp.tool()
def save_article(title: str, text: str) -> dict:
    """Save a draft knowledge base article to the drafts folder only. Nothing is published. A person must review the draft before use."""
    DRAFTS_DIR.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = (DRAFTS_DIR / f"{stamp}_{slugify(title)}.md").resolve()

    # Safety check: the file must land inside the drafts folder
    if DRAFTS_DIR.resolve() not in path.parents:
        return {"error": "Invalid file location"}

    content = f"# {title}\n\nSTATUS: DRAFT - needs human review before use\n\n{text}\n"
    path.write_text(content, encoding="utf-8")
    return {"saved": path.name, "folder": "drafts", "status": "draft"}

@mcp.tool()
def list_tickets() -> list[dict]:
    """List all sample IT support tickets with their id, title and status."""
    return [
        {"id": t["id"], "title": t["title"], "status": t["status"]}
        for t in load_tickets()
    ]

@mcp.tool()
def get_ticket(id: int) -> dict:
    """Return one ticket's full details, including description and resolution."""
    for ticket in load_tickets():
        if ticket["id"] == id:
            return ticket
    return {"error": f"No ticket with id {id}"}

if __name__ == "__main__":
    mcp.run()
