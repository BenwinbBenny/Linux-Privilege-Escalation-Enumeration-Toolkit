import os
import subprocess

GTFO_BINS_FILE = "data/gtfo_bins.txt"


def scan():
    findings = []

    if not os.path.exists(GTFO_BINS_FILE):
        return ["GTFOBins list not found. Skipping SUID check."]

    with open(GTFO_BINS_FILE) as f:
        gtfo_bins = set(f.read().splitlines())

    try:
        output = subprocess.check_output(
            ["find", "/", "-perm", "-4000", "-type", "f"],
            stderr=subprocess.DEVNULL,
            text=True,
        )

        for binary in output.splitlines():
            name = os.path.basename(binary)
            if name in gtfo_bins:
                findings.append(f"[HIGH] {binary} (GTFOBins candidate)")

    except Exception as e:
        findings.append(f"Error during SUID scan: {e}")

    return findings or ["No exploitable SUID binaries found."]
