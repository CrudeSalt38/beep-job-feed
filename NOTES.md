# NOTES
- Broke: min_years took the LAST number in "0-2 yrs"/"1-3 years", so 0-2 and 1-3 posts were wrongly judged (and "0 to 1 year" worked only by luck). Now takes the lowest (first) number.
- Broke: normalize_city looked up aliases case-sensitively ("bangalore" ok, "Bangalore"/"PUNE" not). Now lowercases for lookup and collapses whitespace.
- Broke: dedupe used exact strings, so "DATA ANALYST"/"pune" slipped through. Key is now case- and whitespace-insensitive; tracking params never entered the key, so they were never the issue.
- Added: search() (city alias/case-insensitive, title substring, fresher_only, newest first) and Flask GET /jobs?city=&q=&fresher_only= in app.py. Original function names/signatures unchanged; tests untouched, extra ones in tests/test_search.py.
- Threw away: treating "Delhi"/"New Delhi" or "Bangalore"/"Bengaluru" as one city when deduping (would drop ~18 more posts; the issue only mentions case).
- Not done: no deployment (couldn't from my environment), no frontend track; "Remote" is kept as a city value as in the data.
