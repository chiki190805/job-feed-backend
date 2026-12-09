# NOTES

- `min_years()` used the last number in experience ranges, so “0-2 yrs” and “1-3 years” excluded valid fresher posts.
- Changed it to use the lowest number; Fresher and Internship posts still count as 0 years.
- City cleaning was case-sensitive, so “Bangalore” and “PUNE” were not normalized consistently.
- Made alias lookup case-insensitive and title-cased unknown cities.
- Duplicate checks used raw company/title/city values and full URLs.
- Normalized those fields and removed URL query parameters before comparison.
- Added `search()` with city, title-keyword, and fresher-only filters.
- Added a Flask `GET /jobs` endpoint returning JSON sorted by `posted_on`, newest first.
- Did not add pagination, authentication, caching, or company/description search.