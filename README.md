# Pehla Kadam — Job Feed API

**A simple, fast, fresher-focused job discovery API built with Python and FastAPI.**

[![Live API](https://img.shields.io/badge/API-Live-brightgreen)](https://beep-job-feed-backend-tc24.onrender.com/jobs)
[![FastAPI](https://img.shields.io/badge/Framework-FastAPI-009688)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Language-Python-blue)](https://www.python.org/)

---

## Overview

Pehla Kadam is a lightweight REST API developed for the Beep Engineering backend hiring task.

It uses **325 fictional job posts** supplied with the task and supports city filtering, job-title search, fresher-focused filtering, duplicate removal, and newest-first sorting.

## Live Demo

| Resource | URL |
|---|---|
| Live Jobs API | [Open API](https://beep-job-feed-backend-tc24.onrender.com/jobs) |
| Swagger Documentation | [View API Docs](https://beep-job-feed-backend-tc24.onrender.com/docs) |
| GitHub Repository | [View Source Code](https://github.com/vxhll/beep-job-feed-backend) |

## Features

- **City filtering:** Case-insensitive city matching and supported city aliases.
- **Job-title search:** Case-insensitive substring matching.
- **Fresher filtering:** Includes jobs accepting 0 or 1 years of experience by default.
- **Experience parsing:** Extracts the minimum numeric experience requirement.
- **Duplicate removal:** Compares normalized job details and canonicalized URLs.
- **Date sorting:** Returns newest job posts first.
- **REST API:** Exposes filtering through a FastAPI endpoint.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| FastAPI | REST API |
| Uvicorn | ASGI server |
| Pytest | Automated testing |

## Project Structure

```text
beep-job-feed-backend/
├── data/
│   └── jobs.json
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
├── tests/
│   └── test_feed.py
├── main.py
├── requirements.txt
├── NOTES.md
├── ISSUE.md
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/vxhll/beep-job-feed-backend.git
cd beep-job-feed-backend
```

### 2. Create and activate a virtual environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest -q
```

## Start the API

```bash
python -m uvicorn main:app --reload
```

The local API runs at `http://127.0.0.1:8000`.

Interactive API documentation: `http://127.0.0.1:8000/docs`

---

## API Reference

### `GET /jobs`

Returns job listings based on optional query parameters.

| Parameter | Type | Description | Default |
|---|---|---|---|
| `city` | String | Filter jobs by city | None |
| `q` | String | Search within job titles | None |
| `fresher_only` | Boolean | Return only fresher-eligible jobs | `true` |

### Example Requests

**Get the default fresher job feed**

```http
GET /jobs
```

**Find fresher jobs in Pune**

```http
GET /jobs?city=Pune
```

**Search for analyst roles in Pune**

```http
GET /jobs?city=Pune&q=analyst
```

**Search across all experience levels**

```http
GET /jobs?q=engineer&fresher_only=false
```

### Sample JSON Response

```json
[
  {
    "id": "J156",
    "title": "Data Analyst",
    "company": "Acme Labs",
    "city": "Pune",
    "experience": "0-2 yrs",
    "posted_on": "2026-11-13",
    "url": "https://jobs.example.com/156"
  }
]
```

## Search Function

The core search function is implemented in `jobfeed/feed.py`:

```python
search(
    jobs,
    city=None,
    role_contains=None,
    fresher_only=True
)
```

It removes duplicates, normalizes city names, applies the requested filters, and sorts matching jobs by posting date.

## Implementation Notes

- The supplied test files were preserved.
- Existing public function names were retained.
- The API query parameter `q` maps to `role_contains`.
- Implementation changes are documented in `NOTES.md`.

## Data Disclaimer

All 325 job listings in `data/jobs.json` are fictional sample records supplied specifically for this hiring task. They do not represent actual job vacancies.
