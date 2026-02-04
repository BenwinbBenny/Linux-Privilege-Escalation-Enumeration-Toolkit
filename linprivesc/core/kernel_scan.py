import platform


def scan():
    kernel = platform.release()
    findings = [f"Kernel Version: {kernel}"]

    try:
        major = int(kernel.split(".")[0])
        if major < 5:
            findings.append(
                "[HIGH] Outdated kernel detected — possible privilege escalation CVEs."
            )
        else:
            findings.append("[OK] Kernel version appears modern.")
    except Exception:
        findings.append("Unable to parse kernel version.")

    return findings
