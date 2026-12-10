# Fresher Job Feed

Cleans a list of job posts and shows the ones open to freshers (posts that accept 0 or 1 years of experience). It has a Python search function, a small JSON API and a mobile-first web page.

Live page: <add your deployed link here>

## What it does

- Reads job posts from `data/jobs.json`.
- Normalizes city names, so "bangalore" and "Bangalore" both become "Bengaluru", and "PUNE" becomes "Pune".
- Removes duplicate posts (same company, title and city, ignoring case and extra spaces).
- Keeps posts whose lowest accepted experience is 0 or 1 years. "0-2 yrs", "1-3 years", "Fresher" and "Internship" all count. "5+ years" does not.
- Sorts results newest first.

## Run the tests

```
pip install pytest
python -m pytest
```

## Python

```python
from jobfeed.feed import load, search

jobs = load()
search(jobs)                                      # all fresher jobs, newest first
search(jobs, city="Pune", role_contains="analyst")
search(jobs, fresher_only=False)                  # include experienced posts
```

## API

Start the server from the repo root:

```
python -m jobfeed.server
```

It listens on port 8000. Set the `PORT` environment variable to use another port.

| Request | Returns |
|---|---|
| `GET /jobs` | All fresher jobs |
| `GET /jobs?city=Pune` | Fresher jobs in Pune |
| `GET /jobs?q=analyst` | Fresher jobs with "analyst" in the title |
| `GET /jobs?city=Pune&q=analyst` | Both filters together |
| `GET /jobs?all=1` | Include experienced posts |

Responses are JSON, newest first. No match returns `[]`.

## Web page

`index.html` loads `data/jobs.json` in the browser, applies the same cleaning rules, and shows the fresher feed with a city filter and a search box.

It must be served over HTTP, not opened as a file:

```
python -m http.server
```

Then open `http://localhost:8000`.

To deploy, publish the repo root as a static site (GitHub Pages, Netlify or Vercel). Keep `index.html` and `data/jobs.json` in place.

## Files

| Path | Purpose |
|---|---|
| `jobfeed/feed.py` | Cleaning, filtering and `search()` |
| `jobfeed/server.py` | The `/jobs` endpoint (standard library only) |
| `index.html` | The mobile web page |
| `data/jobs.json` | Job posts |
| `tests/` | Tests |
| `NOTES.md` | What broke, what changed, what was thrown away |

## Data format

Each job needs `company`, `title`, `city` and `experience`. `posted` (a date like `2026-12-07`) is used for sorting, and `url` is used for the Apply link.
