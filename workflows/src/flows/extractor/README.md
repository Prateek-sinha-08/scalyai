# Extractor flow

LangGraph assistant id: `extractor` (see [langgraph.json](../../../langgraph.json)).

## Run state (`/runs/wait` input)

- `doc_link` (string): URL or path readable by PyMuPDF (local dev: `http://localhost:8000/files/...` while the API is up).
- `business_context` (object): optional seed; usually `{}`.
- `missing_fields` (array): optional; usually `[]`.

Output adds populated `business_context` (JSON) and `missing_fields` (dot-path strings).

## Environment

Copy [`.env.example`](../../../.env.example) to `workflows/.env` and set `OPENROUTER_API_KEY`.

## Local dev

```powershell
cd workflows
uv sync
uv run langgraph dev
```

Frontend: `VITE_LANGGRAPH_SERVER_URL=http://localhost:2024`.