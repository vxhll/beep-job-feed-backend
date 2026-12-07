\# Pehla Kadam — Job Feed API



A lightweight Python job-feed API built using \*\*325 fictional job posts\*\* supplied for the Beep Engineering backend hiring task.



The API provides city-based filtering, job-title search, fresher-focused filtering, duplicate removal, and newest-first sorting.



\## Live Deployment



\- \*\*Live API:\*\* https://beep-job-feed-backend-tc24.onrender.com/jobs

\- \*\*Interactive API Documentation:\*\* https://beep-job-feed-backend-tc24.onrender.com/docs

\- \*\*GitHub Repository:\*\* https://github.com/vxhll/beep-job-feed-backend



\## Features



\- \*\*City filtering:\*\* Case-insensitive city matching with support for known city aliases.

\- \*\*Job-title search:\*\* Case-insensitive substring matching against job titles.

\- \*\*Fresher filtering:\*\* Includes jobs accepting candidates with 0 or 1 years of experience by default.

\- \*\*Experience parsing:\*\* Extracts the minimum numeric experience requirement.

\- \*\*Duplicate removal:\*\* Detects duplicate jobs using normalized company, title, city, and canonicalized URLs.

\- \*\*Newest-first sorting:\*\* Orders results by posting date, with missing dates placed last.

\- \*\*REST API:\*\* Exposes job search through a FastAPI endpoint.



\## Technology Stack



\- Python

\- FastAPI

\- Uvicorn

\- Pytest



\## Project Structure



```text

beep-job-feed-backend/

│

├── data/

│   └── jobs.json

│

├── jobfeed/

│   ├── \_\_init\_\_.py

│   └── feed.py

│

├── tests/

│   └── test\_feed.py

│

├── main.py

├── requirements.txt

├── NOTES.md

├── ISSUE.md

└── README.md

```



\## Getting Started



\### 1. Clone the repository



```bash

git clone https://github.com/vxhll/beep-job-feed-backend.git

cd beep-job-feed-backend

```



\### 2. Create and activate a virtual environment



\*\*Windows:\*\*



```bash

python -m venv .venv

.venv\\Scripts\\activate

```



\*\*macOS/Linux:\*\*



```bash

python -m venv .venv

source .venv/bin/activate

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\## Run the Tests



From the repository root:



```bash

python -m pytest -q

```



\## Run the API Locally



```bash

python -m uvicorn main:app --reload

```



The API will be available at:



`http://127.0.0.1:8000`



Interactive Swagger documentation:



`http://127.0.0.1:8000/docs`



\## API Usage



\### Endpoint



`GET /jobs`



| Query Parameter | Description | Default |

|---|---|---|

| `city` | Filter jobs by city | None |

| `q` | Search job titles by substring | None |

| `fresher\_only` | Include only fresher-eligible jobs | `true` |



\### Example Requests



\*\*1. Get the default fresher job feed\*\*



```http

GET /jobs

```



\*\*2. Find fresher jobs in Pune\*\*



```http

GET /jobs?city=Pune

```



\*\*3. Search for analyst roles in Pune\*\*



```http

GET /jobs?city=Pune\&q=analyst

```



\*\*4. Search engineer roles across all experience levels\*\*



```http

GET /jobs?q=engineer\&fresher\_only=false

```



\### Example Response



```json

\[

&#x20; {

&#x20;   "id": "J156",

&#x20;   "title": "Data Analyst",

&#x20;   "company": "Acme Labs",

&#x20;   "city": "Pune",

&#x20;   "experience": "0-2 yrs",

&#x20;   "posted\_on": "2026-11-13",

&#x20;   "url": "https://jobs.example.com/156"

&#x20; }

]

```



\## Search Function



The core search function is available in `jobfeed/feed.py`:



```python

search(

&#x20;   jobs,

&#x20;   city=None,

&#x20;   role\_contains=None,

&#x20;   fresher\_only=True

)

```



It supports:



\- Optional city filtering with alias normalization.

\- Case-insensitive job-title substring matching.

\- Optional fresher-only filtering.

\- Duplicate removal before returning results.

\- Newest-first ordering using `posted\_on`.



\## Data Disclaimer



All job posts in `data/jobs.json` are fictional sample records supplied for this hiring task. They do not represent actual job vacancies.



\---



\*\*Built as part of the Beep Engineering Backend Hiring Task.\*\*

