# pfSense Log Parser
#Author: Anthony LaSalle
# Portfolio: alasall0.github.io
#
# Reads a pfSense firewall log file and generates a summary report showing:
# - Total blocked vs passed connections
# - Block rate percentage
# - Top offending source IPs sorted by frequency
#
# Usage: python3 log_parser.py

from datetime import datetime

print("log parser starting...")

log_file = "pfsense.log"
report_file = "log_report.txt"

blocked_count = 0
passed_count = 0
blocked_src_ips = {}
blocked_ports = {}

print("Will read from:", log_file)
print("Will write to:", report_file)

with open(log_file, "r") as f:
    for line in f:
        if "filterlog" in line:
            after_colon = line.split("filterlog[1234]: ")[1]
            fields = after_colon.split(",")
            action = fields[6]
            src_ip = fields[18]
            dst_port = fields[21]

            if action == "block":
                blocked_count += 1
                if src_ip in blocked_src_ips:
                    blocked_src_ips[src_ip] += 1
                else:
                    blocked_src_ips[src_ip] = 1
                if dst_port in blocked_ports:
                    blocked_ports[dst_port] += 1
                else:
                    blocked_ports[dst_port] = 1
            elif action == "pass":
                passed_count +=1

sorted_ips = sorted(blocked_src_ips.items(), key=lambda x: x[1], reverse=True)
total = blocked_count + passed_count
block_rate = (blocked_count / total) * 100
sorted_ports = sorted(blocked_ports.items(), key=lambda x: x[1], reverse=True)

with open(report_file, "w") as out:
    out.write("=== pfSense Log Summary Report ===\n")
    out.write("=" * 40 + "\n")
    out.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    out.write("\n")
    out.write(f"Total connections: {total}\n")
    out.write(f"Blocked Connections: {blocked_count}\n")
    out.write(f"Passed Connections: {passed_count}\n")
    out.write(f"Block rate: {block_rate:.1f}%\n")
    out.write("\n")
    out.write("Blocked Source IPs:\n")
    for ip, count in sorted_ips:
        out.write(f"  {ip} - {count} times\n")
    out.write("\n")
    out.write("Most Targeted Ports:\n")
    for port, count in sorted_ports:
        out.write(f"  Port {port} - {count} times\n")
    out.write("=" * 40 + "\n")

print("Report written to:", report_file)
