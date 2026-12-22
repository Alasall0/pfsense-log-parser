# pfSense Log Parser

A short Python script that reads a pfSense firewall log and writes a plain text summary of what was blocked, where it came from, and which ports were targeted. It is the first automation script in my [home lab portfolio](https://alasall0.github.io).

## Why I built it

A raw firewall log answers one question at a time. A summary shows the pattern, such as a single source responsible for most of the blocked traffic, and gives a reviewer something to act on.

## What it reports

- Total, blocked, and passed connections
- Block rate as a percentage
- Blocked source addresses, sorted by count
- Targeted destination ports, sorted by count

## Usage

Place the log next to the script as `pfsense.log`, then run it. The script uses the standard library only.

```bash
python3 log_parser.py
```

The summary is written to `log_report.txt`. Both files are excluded from version control because firewall logs contain internal addressing.

## Example output

Values below are fabricated to show the format.

```text
=== pfSense Log Summary Report ===
========================================
Generated: 2026-03-28 19:00:00

Total connections: 4
Blocked Connections: 3
Passed Connections: 1
Block rate: 75.0%

Blocked Source IPs:
  203.0.113.10 - 2 times
  198.51.100.7 - 1 times

Most Targeted Ports:
  Port 22 - 2 times
  Port 3389 - 1 times
========================================
```

## Known limitations

1. **The process ID is fixed.** The script splits each line on `filterlog[1234]: `, so a log with a different process ID will stop it. Replacing the split with a pattern match would fix this.
2. **IPv4 TCP and UDP only.** Field positions are fixed for that format. Other protocols place values in different positions.
3. **An empty log causes an error.** The block rate divides by the total without checking for zero.
4. **File names are fixed.** Input and output paths are set in the script.

## Related repositories

- [splunk-siem-detections](https://github.com/Alasall0/splunk-siem-detections), where firewall logs are now collected and searched at scale
- [network-security-baseline](https://github.com/Alasall0/network-security-baseline), the firewall policy behind the logs

## Author

Anthony LaSalle. [Portfolio](https://alasall0.github.io) and [LinkedIn](https://www.linkedin.com/in/anthony-lasalle-1819891b7).
