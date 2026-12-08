"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    if not os.path.exists(path):  # also work when run from another directory
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "jobs.json")
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = tuple(" ".join(str(x).split()).lower()
                  for x in (j["company"], j["title"], j["city"]))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city (case/alias-insensitive) and title substring; newest first."""
    out = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city:
        want = normalize_city(city)
        out = [j for j in out if j["city"] == want]
    if role_contains:
        q = role_contains.strip().lower()
        out = [j for j in out if q in j["title"].lower()]
    return sorted(out, key=lambda j: (j.get("posted_on") or "", j.get("id") or ""), reverse=True)
