"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join((city or "").split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1

def _norm(s):
    return " ".join((s or "").split()).lower()

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, ignoring case)."""
    seen, out = set(), []
    for j in jobs:
        k = (_norm(j.get("company")), _norm(j.get("title")), _norm(normalize_city(j.get("city"))))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

DATE_KEYS = ("posted", "posted_at", "posted_on", "date", "date_posted", "created_at")

def _posted(job):
    """Sortable date string (ISO sorts correctly); missing dates sort last."""
    for k in DATE_KEYS:
        if job.get(k):
            return str(job[k])
    return ""

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and return jobs newest first."""
    out = [dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs)]
    if fresher_only:
        out = [j for j in out if is_fresher(j)]
    if city:
        want = normalize_city(city)
        out = [j for j in out if j["city"] == want]
    if role_contains:
        q = role_contains.strip().lower()
        out = [j for j in out if q in (j.get("title") or "").lower()]
    return sorted(out, key=_posted, reverse=True)
