"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city casing, whitespace, and known city aliases."""
    c = " ".join(city.strip().split())
    if not c:
        return c
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = str(experience).lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def _canonical_url(url):
    """Remove common tracking parameters while preserving meaningful query data."""
    if not url:
        return ""
    parts = urlsplit(url.strip())
    query = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.casefold().startswith("utm_")
        and key.casefold() not in {"fbclid", "gclid", "yclid", "ref", "source"}
    ]
    return urlunsplit((
        parts.scheme.casefold(),
        parts.netloc.casefold(),
        parts.path.rstrip("/") or "/",
        urlencode(sorted(query)),
        "",
    ))


def dedupe(jobs):
    """Remove duplicate posts using case-insensitive company/title/city identity."""
    seen, seen_urls, out = set(), set(), []
    for j in jobs:
        key = tuple(
            " ".join(str(j[field]).split()).casefold()
            for field in ("company", "title", "city")
        )
        url = _canonical_url(j.get("url"))
        if key in seen or (url and url in seen_urls):
            continue
        seen.add(key)
        if url:
            seen_urls.add(url)
        out.append(j)
    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and role text, returning newest posts first."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)
    ]

    if city and city.strip():
        wanted_city = normalize_city(city).casefold()
        results = [j for j in results if normalize_city(j["city"]).casefold() == wanted_city]

    if role_contains and role_contains.strip():
        needle = role_contains.strip().casefold()
        results = [j for j in results if needle in str(j.get("title", "")).casefold()]

    # ISO YYYY-MM-DD dates sort chronologically as strings. Missing dates go last.
    results.sort(key=lambda j: str(j.get("posted_on") or ""), reverse=True)
    return results
