# Notes
- `normalize_city` handled aliases case-sensitively; it now normalizes casing and whitespace.
- `min_years` selected the last range value; it now selects the minimum numeric value.
- `dedupe` used case-sensitive identity; it now compares normalized company, title, and city.
- Duplicate URL tracking parameters are ignored when checking URL identity.
- Added `search()` with city, title-substring, and fresher filters; results are newest first.
- Added a FastAPI `GET /jobs` endpoint (`q` maps to `role_contains`).
- Kept the supplied tests and original public function names unchanged.
- No original functionality or source data was intentionally discarded.
