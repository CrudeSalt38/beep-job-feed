from jobfeed.feed import load, search, fresher_feed, normalize_city, min_years
from app import app


def test_extra_city_and_years_cases():
    assert normalize_city("  gurgaon ") == "Gurugram"
    assert normalize_city("NAVI MUMBAI") == "Mumbai"
    assert min_years("0 to 1 year") == 0
    assert min_years("Freshers welcome") == 0
    assert min_years("2+ years") == 2


def test_search_filters_and_sorts():
    jobs = load()
    res = search(jobs, city="pune", role_contains="ANALYST")
    assert res and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in res)
    dates = [j["posted_on"] for j in res]
    assert dates == sorted(dates, reverse=True)
    assert len(search(jobs)) == len(fresher_feed(jobs))
    assert len(search(jobs, fresher_only=False)) > len(search(jobs))


def test_search_alias_city():
    jobs = load()
    assert search(jobs, city="Bangalore") == search(jobs, city="Bengaluru")


def test_endpoint():
    c = app.test_client()
    r = c.get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200
    assert all(j["city"] == "Pune" for j in r.get_json())
