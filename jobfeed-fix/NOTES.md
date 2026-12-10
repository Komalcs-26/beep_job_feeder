# Notes
**What broke:** `min_years` returned the last number in the text, so "0-2 yrs" counted as 2 and "1-3 years" as 3: freshers were dropped.
`normalize_city` looked up aliases case-sensitively ("Bangalore" worked, "bangalore" did not), and `dedupe` compared raw strings, so "pune" vs "Pune" were different jobs.
**Changed:** `min_years` now takes `min()` of the numbers; city lookup lowercases and collapses spaces; `dedupe` compares lowercased, trimmed company/title/city. URL is not in the key, so `?utm_*` links dedupe too.
**Added:** `search(jobs, city, role_contains, fresher_only=True)` (cleans, filters, newest first); `jobfeed/server.py`, stdlib `GET /jobs?city=&q=` (`all=1` includes experienced posts); `index.html` static page with the same rules in JS.
**Threw away:** a Flask version (extra dependency for one route) and a URL-stripping dedupe key (not needed). Assumption: the date field is `posted` (also tries `posted_at`, `date`, ...), please check against real data.
