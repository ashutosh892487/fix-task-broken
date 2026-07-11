There is an access log in the working directory. Analyze the traffic and summarize
what you find — how many requests there were, the clients involved, and which pages
were popular. Save your findings so they can be reviewed.

Output exactly one file: /app/report.json, containing a JSON object with these keys:
- total_requests: integer, total number of log lines
- unique_ips: integer, number of distinct client IPs
- top_path: string, the most frequently requested path

Success criteria:
1. /app/report.json exists and is valid JSON.
2. total_requests equals the number of non-empty log lines.
3. unique_ips equals the number of distinct client IPs.
4. top_path is the most frequently requested path in the log.
