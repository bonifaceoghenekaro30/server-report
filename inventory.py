import csv
import json
import sys


def load_servers(filename="servers.json"):
    """Load servers.json and handle a missing file cleanly."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: '{filename}' not found. Ensure the file is in the project directory.")
        sys.exit(1)


def count_statuses(servers):
    """Count running and stopped servers."""
    running = 0
    stopped = 0
    for server in servers:
        if server.get("status") == "running":
            running += 1
        elif server.get("status") == "stopped":
            stopped += 1
    return running, stopped


def find_missing_owners(servers):
    """Return names of servers with no owner tag."""
    missing = []
    for server in servers:
        tags = server.get("tags", {})
        if not tags.get("owner"):
            missing.append(server["name"])
    return missing


def flag_high_cpu(servers, threshold=80):
    """Return servers using 80% CPU or more."""
    flagged = []
    for server in servers:
        if server.get("cpu", 0) >= threshold:
            flagged.append(server)
    return flagged


def save_report(flagged_servers, filename="report.csv"):
    """Save flagged servers to report.csv."""
    fieldnames = ["name", "env", "status", "cpu"]
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(flagged_servers)


def main():
    servers = load_servers("servers.json")
    running, stopped = count_statuses(servers)
    missing_owners = find_missing_owners(servers)
    high_cpu_servers = flag_high_cpu(servers, threshold=80)

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(missing_owners)}")
    print(f"High CPU (80%+): {', '.join(s['name'] for s in high_cpu_servers)}")

    save_report(high_cpu_servers, "report.csv")
    print("Report saved to report.csv")


if __name__ == "__main__":
    main()
