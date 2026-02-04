#!/usr/bin/env python3
import os

from core import (
    system_info,
    suid_scan,
    permission_scan,
    cron_scan,
    service_scan,
    kernel_scan,
)
from core.reporter import write_report, init_report

REPORT_FILE = "reports/report.txt"


def main():
    os.makedirs("reports", exist_ok=True)
    init_report(REPORT_FILE)

    print("[*] Linux Privilege Escalation Enumeration Toolkit\n")

    write_report(REPORT_FILE, "System Information", system_info.collect())
    write_report(REPORT_FILE, "SUID / SGID Binaries", suid_scan.scan())
    write_report(REPORT_FILE, "Weak Permissions", permission_scan.scan())
    write_report(REPORT_FILE, "Cron Job Vulnerabilities", cron_scan.scan())
    write_report(REPORT_FILE, "Misconfigured Services", service_scan.scan())
    write_report(REPORT_FILE, "Kernel Vulnerability Check", kernel_scan.scan())

    print(f"[+] Scan completed. Report saved to {REPORT_FILE}")


if __name__ == "__main__":
    main()
