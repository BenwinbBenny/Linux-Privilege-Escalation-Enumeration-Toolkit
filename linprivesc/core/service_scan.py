import subprocess


def scan():
    results = []

    try:
        services = subprocess.check_output(
            ["systemctl", "list-unit-files"],
            stderr=subprocess.DEVNULL,
            text=True,
        )

        for line in services.splitlines():
            if ".service" in line:
                results.append(f"[SERVICE] {line}")

    except Exception:
        return ["systemctl not available."]

    return results[:30] or ["No suspicious services detected."]
