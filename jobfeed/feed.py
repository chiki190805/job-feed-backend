"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from urllib.parse import urlsplit, urlunsplit
from datetime import datetime


CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def normalize_city(city):
    key = city.strip().lower()
    return CITY_ALIASES.get(key, city.strip().title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    experience = experience.lower()

    if "fresher" in experience or "intern" in experience:
        return 0

    numbers = re.findall(r"\d+", experience)
    return min(map(int, numbers)) if numbers else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    years = min_years(job["experience"])
    return years is not None and years <= 1


def _canonical_url(url):
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen = set()
    unique_jobs = []

    for job in jobs:
        key = (
            job["company"].strip().lower(),
            job["title"].strip().lower(),
            normalize_city(job["city"]).lower(),
            _canonical_url(job["url"]),
        )

        if key not in seen:
            seen.add(key)
            unique_jobs.append(job)

    return unique_jobs


def fresher_feed(jobs):
    return [
        dict(job, city=normalize_city(job["city"]))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]

def _posted_on(job):
    value = job.get("posted_on")

    if not value:
        return datetime.min

    return datetime.fromisoformat(str(value))


def search(jobs, city=None, role_contains=None, fresher_only=True):
    results = jobs

    if fresher_only:
        results = [job for job in results if is_fresher(job)]

    if city:
        wanted_city = normalize_city(city).lower()
        results = [
            job for job in results
            if normalize_city(job["city"]).lower() == wanted_city
        ]

    if role_contains:
        needle = role_contains.strip().lower()
        results = [
            job for job in results
            if needle in job["title"].lower()
        ]

    return sorted(results, key=_posted_on, reverse=True)