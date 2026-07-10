There's a web server access log at /app/access.log, one request per line in the usual Apache style. The client IP is the first field on each line and the quoted part is the request line, like "GET /index.html HTTP/1.1".

Analyze the log and produce a summary report. To be precise:

1. Write /app/report.json as a single valid JSON object with exactly the keys total_requests, unique_ips and top_path, nothing else.
2. total_requests must be the total number of requests in the log, as an integer. Every non-empty line counts as one request.
3. unique_ips must be the number of distinct client IP addresses seen in the log, as an integer.
4. top_path must be the request path that appears most often, as a string, written exactly as it appears in the request line, for example "/index.html".

The report has to parse with a standard JSON parser. Grading looks only at /app/report.json.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
