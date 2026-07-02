Analyze the Apache-style access log located at `/app/access.log`. 



Generate a JSON summary report and save it exactly to `/app/report.json`. The output JSON object must contain the following keys and metrics:

1\. `total\_requests`: The absolute number of log rows/requests recorded.

2\. `unique\_ips`: The count of unique client IP addresses found.

3\. `top\_path`: The single most popular page/URL path queried across all entries.

