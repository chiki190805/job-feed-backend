# NOTES

- Experience ranges like “0-2 yrs” and “1-3 years” were checked using the wrong number, so some fresher jobs were missing.
- I changed the code to use the lowest number in the range.
- City names were case-sensitive, so “Bangalore” and “PUNE” were not cleaned properly.
- I made city name matching ignore capital letters.
- Duplicate jobs were not detected when titles, cities, or URLs had different capital letters or tracking links.
- I normalized these details and removed URL tracking parameters before checking duplicates.
- I added a search function for city, job title, and fresher-only jobs.
- I added a Flask API at `/jobs` that returns results sorted from newest to oldest.
- I did not add login, pagination, caching, or search inside job descriptions.
