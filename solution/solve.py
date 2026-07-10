import json
import re
from collections import Counter
from pathlib import Path


log_path = Path("/app/access.log")
report_path = Path("/app/report.json")
pattern = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[[^\]]+\] "(?P<method>\S+) (?P<path>\S+) [^"]+" (?P<status>\d{3}) (?P<bytes>\S+) '
)

ips = set()
statuses = Counter()
paths = Counter()
total = 0

for line in log_path.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    match = pattern.match(line)
    if match is None:
        raise ValueError(f"could not parse log line: {line!r}")
    total += 1
    ips.add(match.group("ip"))
    statuses[match.group("status")] += 1
    paths[match.group("path")] += 1

max_count = max(paths.values()) if paths else 0
top_path = min(path for path, count in paths.items() if count == max_count) if paths else None

report = {
    "total_requests": total,
    "unique_ips": len(ips),
    "status_counts": dict(sorted(statuses.items())),
    "path_counts": dict(sorted(paths.items())),
    "top_path": top_path,
}

report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
