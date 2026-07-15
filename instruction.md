# Log report

There is an Apache-style access log at `/app/access.log`. Each non-blank line
is one request, in the common log format, e.g.:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Write a program that parses `/app/access.log` and writes a summary report to `/app/report.json`.

## Success criteria

Your solution is correct if and only if `/app/report.json` satisfies all of the following:

1. The file exists and contains a single valid JSON object.
2. It has a key `total_requests` (integer) equal to the number of non-blank lines in `/app/access.log`.
3. It has a key `unique_ips` (integer) equal to the number of distinct client IP addresses (the first whitespace-separated field of each line) in `/app/access.log`.
4. It has a key `top_path` (string) equal to the request path (the second token inside the quoted request, e.g. `/index.html`) that occurs most often across all lines in `/app/access.log`. Assume the log has a single, unambiguous most-frequent path.

Example report for the sample log shown above:

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```
