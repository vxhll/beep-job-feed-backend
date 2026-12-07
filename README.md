# Pehla Kadam Job Feed

A small Python job feed built from the supplied 325 fictional job posts.

## Setup

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run the tests

```bash
pytest -q
```

## Run the API

From the repository root:

```bash
uvicorn main:app --reload
```

The API is available at `http://127.0.0.1:8000`.

Examples:

- `GET /jobs` — newest-first fresher feed (default)
- `GET /jobs?city=Pune` — fresher jobs in Pune
- `GET /jobs?city=Pune&q=analyst` — fresher analyst roles in Pune
- `GET /jobs?q=engineer&fresher_only=false` — all experience levels matching engineer

Interactive API documentation: `http://127.0.0.1:8000/docs`.

## Search function

`jobfeed.feed.search(jobs, city=None, role_contains=None, fresher_only=True)`

- City matching is case-insensitive and uses the feed's city aliases.
- `role_contains` performs a case-insensitive substring match against the job title.
- Fresher mode includes roles accepting 0 or 1 years of experience.
- Results are sorted by `posted_on`, newest first.

All job posts in `data/jobs.json` are fictional and supplied for this hiring task.
