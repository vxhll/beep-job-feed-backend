🚀 Pehla Kadam — Job Feed API



<p align="center">   <strong>A Simple, Fast \& Fresher-Focused Job Discovery API</strong>   <br />   Built with Python and FastAPI for the Beep Engineering Backend Hiring Task. </p>



<p align="center">   <a href="https://beep-job-feed-backend-tc24.onrender.com/jobs">     <img src="https://img.shields.io/badge/API-Live-brightgreen?style=for-the-badge" alt="Live API" />   </a>   <a href="https://github.com/vxhll/beep-job-feed-backend">     <img src="https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge\&logo=github" alt="GitHub Repository" />   </a>   <a href="https://beep-job-feed-backend-tc24.onrender.com/docs">     <img src="https://img.shields.io/badge/Swagger-API%20Docs-green?style=for-the-badge\&logo=swagger" alt="Swagger Documentation" />   </a> </p>



📌 Overview



Pehla Kadam is a lightweight REST API designed to help users discover relevant job opportunities through flexible search and filtering.



Built using 325 fictional job posts supplied for the Beep Engineering backend hiring task, the API supports city-based filtering, job-title search, fresher eligibility, duplicate removal, and newest-first sorting.



🌐 Live Demo



Resource



Link



🚀 Live Jobs API



Open API



📖 Swagger Documentation



Explore API



💻 GitHub Repository



View Source Code



✨ Key Features



Feature



Description



📍 City Filtering



Case-insensitive city matching with supported city aliases



🔎 Job Search



Search job titles using case-insensitive substring matching



🎓 Fresher-Friendly



Includes jobs accepting 0 or 1 years of experience by default



📊 Experience Parsing



Extracts the minimum numeric experience requirement



♻️ Duplicate Removal



Identifies duplicates using normalized job details and canonicalized URLs



🕒 Latest Jobs First



Sorts results by posting date, newest first



⚡ REST API



Provides job search through a FastAPI endpoint



🛠️ Tech Stack



<p>   <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square\&logo=python\&logoColor=white" alt="Python" />   <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square\&logo=fastapi\&logoColor=white" alt="FastAPI" />   <img src="https://img.shields.io/badge/Uvicorn-4051B5?style=flat-square" alt="Uvicorn" />   <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square\&logo=pytest\&logoColor=white" alt="Pytest" /> </p>



📂 Project Structure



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



⚙️ Getting Started



Follow these steps to run the project locally.



1\. Clone the repository



git clone https://github.com/vxhll/beep-job-feed-backend.git

cd beep-job-feed-backend



2\. Create a virtual environment



Windows



python -m venv .venv

.venv\\Scripts\\activate



macOS / Linux



python -m venv .venv

source .venv/bin/activate



3\. Install dependencies



pip install -r requirements.txt



🧪 Run Tests



Execute the supplied test suite from the project root:



python -m pytest -q



▶️ Start the API



Run the development server:



python -m uvicorn main:app --reload



The local API will be available at:



http://127.0.0.1:8000



Interactive Swagger documentation:



http://127.0.0.1:8000/docs



🔍 API Reference



GET /jobs



Returns job listings based on the supplied query parameters.



Query Parameters



Parameter



Type



Description



Default



city



String



Filter jobs by city



None



q



String



Search within job titles



None



fresher\_only



Boolean



Return only fresher-eligible jobs



true



Example Requests



1\. Get the default fresher job feed



GET /jobs



2\. Find fresher jobs in Pune



GET /jobs?city=Pune



3\. Search for analyst roles in Pune



GET /jobs?city=Pune\&q=analyst



4\. Search engineer roles across all experience levels



GET /jobs?q=engineer\&fresher\_only=false



Sample JSON Response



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



🧠 Core Search Logic



The main search function is implemented in jobfeed/feed.py.



search(

&#x20;   jobs,

&#x20;   city=None,

&#x20;   role\_contains=None,

&#x20;   fresher\_only=True

)



It performs the following operations:



Removes duplicate job listings.



Normalizes city names and supported aliases.



Filters jobs by city when requested.



Matches job titles using case-insensitive substring search.



Applies the fresher eligibility filter when enabled.



Sorts matching jobs by posting date, newest first.



📋 Implementation Notes



Original supplied test files were preserved.



Existing public function names were retained.



API query parameter q maps to the role\_contains search argument.



Implementation decisions and changes are documented in NOTES.md.



⚠️ Data Disclaimer



All 325 job listings in data/jobs.json are fictional sample records supplied specifically for this hiring task. They do not represent actual job vacancies.



<p align="center">   <strong>Built with Python \& FastAPI</strong>   <br />   <sub>Beep Engineering — Backend Hiring Task · December 2026</sub> </p>

