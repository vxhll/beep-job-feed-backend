"""HTTP API for the job feed."""
from pathlib import Path

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

app = FastAPI(title="Pehla Kadam Job Feed", version="1.0.0")
DATA_FILE = Path(__file__).resolve().parent / "data" / "jobs.json"


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None),
    q: str | None = Query(default=None, description="Search job titles"),
    fresher_only: bool = Query(default=True),
):
    jobs = load(DATA_FILE)
    return search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only,
    )
