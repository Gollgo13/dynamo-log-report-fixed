You are in `/app`. Write a JSON report at `/app/report.json` by parsing the local access log at `/app/access.log`.

The log uses the common combined access-log shape. Each line includes a client IP, timestamp, request method and path, status code, response byte count, referrer, and user agent. The report must be valid JSON with deterministic key names and values.

Success criteria:

1. `/app/report.json` exists and is valid JSON.
2. The top-level object contains `total_requests`, equal to the number of log entries.
3. The top-level object contains `unique_ips`, equal to the number of distinct client IP addresses.
4. The top-level object contains `status_counts`, an object whose string keys are HTTP status codes and whose values are request counts.
5. The top-level object contains `path_counts`, an object whose keys are request paths and whose values are request counts.
6. The top-level object contains `top_path`, equal to the most requested path; if paths are tied, choose the lexicographically smallest path among the tied paths.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
