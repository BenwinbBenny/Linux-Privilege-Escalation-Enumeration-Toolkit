import subprocess


def scan():
    findings = []

    checks = [
        ("World Writable Files", ["find", "/", "-type", "f", "-perm", "-0002"]),
        ("World Writable Directories", ["find", "/", "-type", "d", "-perm", "-0002"]),
    ]

    for title, cmd in checks:
        try:
            output = subprocess.check_output(
                cmd, stderr=subprocess.DEVNULL, text=True
            )
            if output.strip():
                findings.append(f"[!] {title}:\n{output.strip()}")
        except Exception:
            pass

    return findings or ["No dangerous writable files found."]
