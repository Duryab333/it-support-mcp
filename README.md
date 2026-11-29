# IT Support Assistant (MCP prototype)

A small MCP server in Python that lets an AI assistant in Claude Desktop read sample IT support tickets and save knowledge base drafts.

**No real data. A person reviews every draft.**

## What it does
- `list_tickets()`: lists the sample tickets (id, title, status).
- `get_ticket(id)`: returns one ticket's description and resolution.
- `save_article(title, text)`: saves a draft Markdown article to the `drafts/` folder only. Nothing is published.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "mcp<2"
```

Connect it to Claude Desktop by adding the server to `claude_desktop_config.json` [describe your setup, e.g. WSL and the distro name].

## Limits
- Tickets are invented. The data is in `tickets.json`.
- No connection to a real ticketing, knowledge base or identity system.
- Drafts are not checked for accuracy by the tool. Specific steps, menu paths and policies may be wrong.
- `save_article` writes files, so it's the only tool with side effects. It is restricted to `drafts/`.
- Known issue: the saved file repeats the title as a heading.

## Human review
Every draft must be read against its ticket before anyone uses it. In a test of 8 tickets, [state your counts from review_log.md, e.g. "X drafts needed minor edits and Y needed major edits"]. Drafts for open tickets without a resolution produced invented procedures, so they must be checked closely.

## Files
- `server.py`: the MCP server
- `tickets.json`: 8 invented tickets
- `drafts/`: generated drafts (not committed)
- `review_log.md`: my review notes (not committed)
