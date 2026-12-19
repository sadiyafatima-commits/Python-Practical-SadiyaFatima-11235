# Multi-File Log Analyzer

from collections import Counter
from datetime import datetime

# Create sample server log file
logs = [
    "2026-12-18 10:00:00 INFO Server started successfully",
    "2026-12-18 10:01:00 INFO User logged in",
    "2026-12-18 10:02:00 WARNING Low memory",
    "2026-12-18 10:03:00 ERROR Database connection failed",
    "2026-12-18 10:04:00 INFO Request received",
    "2026-12-18 10:05:00 INFO Server running",
    "2026-12-18 10:06:00 WARNING High CPU usage",
    "2026-12-18 10:07:00 ERROR File not found",
    "2026-12-18 10:08:00 INFO User logged out",
    "2026-12-18 10:09:00 INFO Request completed",
    "2026-12-18 10:10:00 ERROR Network error",
    "2026-12-18 10:11:00 INFO Server started",
    "2026-12-18 10:12:00 WARNING Disk space low",
    "2026-12-18 10:13:00 INFO User logged in",
    "2026-12-18 10:14:00 ERROR Database failed",
    "2026-12-18 10:15:00 INFO Request received",
    "2026-12-18 10:16:00 WARNING Slow response",
    "2026-12-18 10:17:00 INFO Server running",
    "2026-12-18 10:18:00 ERROR Connection failed",
    "2026-12-18 10:19:00 INFO Task completed"
]

# Write log file
with open("server.log", "w") as f:
    f.write("\n".join(logs))

# Read log file
with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()

total_lines = len(lines)
total_words = len(words)
total_chars = len(data)

info = data.count("INFO")
warning = data.count("WARNING")
error = data.count("ERROR")

# Find top 5 frequent words
clean_words = [w.strip(".,:") for w in words]
top_words = Counter(clean_words).most_common(5)

# Generate report
with open("report.txt", "w") as f:
    f.write("SERVER LOG ANALYSIS REPORT\n")
    f.write("-------------------------\n")
    f.write(f"Total Lines: {total_lines}\n")
    f.write(f"Total Words: {total_words}\n")
    f.write(f"Total Characters: {total_chars}\n")
    f.write(f"INFO: {info}\n")
    f.write(f"WARNING: {warning}\n")
    f.write(f"ERROR: {error}\n")
    f.write(f"Top 5 Words: {top_words}\n")

# Append execution time
with open("audit.txt", "a") as f:
    f.write("Executed at: " + str(datetime.now()) + "\n")

print("Log Analysis Completed!")
print("Report saved in report.txt")
print("Audit saved in audit.txt")