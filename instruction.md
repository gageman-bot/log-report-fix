Analyze the Apache-style access log at /app/access.log and write a valid JSON report to /app/report.json.

Your report must meet these success criteria:

1. Include a total_requests integer containing the total number of non-empty requests in the log.
2. Include a unique_ips integer containing the number of distinct client IP addresses in the log.
3. Include a top_path string containing the request path that appears most often in the log.
