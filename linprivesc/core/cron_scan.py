import os


def scan():
    findings = []
    cron_paths = ["/etc/crontab", "/etc/cron.d"]

    for path in cron_paths:
        if not os.path.exists(path):
            continue

        findings.append(f"[INFO] Found cron config: {path}")

        if os.path.isfile(path) and os.access(path, os.W_OK):
            findings.append(f"[HIGH] Writable cron file: {path}")

        elif os.path.isdir(path):
            for root, _, files in os.walk(path):
                for file in files:
                    full = os.path.join(root, file)
                    if os.access(full, os.W_OK):
                        findings.append(f"[HIGH] Writable cron script: {full}")

    return findings or ["No cron misconfigurations found."]
