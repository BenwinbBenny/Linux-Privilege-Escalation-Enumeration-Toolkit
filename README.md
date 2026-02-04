# 🛡️ Linux Privilege Escalation Enumeration Toolkit

A modular Linux privilege escalation enumeration tool written in Python.  
Designed for **penetration testers**, **red teamers**, **CTF players**, and **system administrators** to quickly identify misconfigurations that could allow a low-privileged user to escalate to root.

> ⚠️ **Disclaimer**  
> This tool performs **enumeration only**. It does **not** exploit vulnerabilities.

## 📌 Features

- Modular, extensible architecture  
- Fast local enumeration  
- Human-readable reporting  
- GTFOBins-aware SUID scanning  
- Minimal dependencies (**Python 3 standard library only**)
## 📂 Project Structure

```text
linprivesc/
│
├── main.py                   # Entry point
├── reports/
│   └── report.txt            # Generated scan report
│
├── core/                     # Core enumeration modules
│   ├── __init__.py
│   ├── reporter.py
│   ├── system_info.py
│   ├── suid_scan.py
│   ├── permission_scan.py
│   ├── cron_scan.py
│   ├── service_scan.py
│   └── kernel_scan.py
│
├── data/
│   └── gtfo_bins.txt         # GTFOBins binary list
│
└── README.md
```
## 🚀 Usage

### Requirements

- Linux OS  
- Python **3.6+**  
- Standard user access  
- Root access is **not required**, but will increase findings
---
### 🔄 Code Execution Flow

   flowchart
  
    A[Start: main.py] --> B[Initialize Reporter]
    B --> C[Load GTFOBins List]

    C --> D[System Information Scan]
    D --> D1[Collect User / UID / Groups]
    D --> D2[Detect OS & Kernel Version]

    D --> E[SUID / SGID Scan]
    E --> E1[Enumerate SUID Binaries]
    E1 --> E2[Compare with GTFOBins]
    E2 --> E3[Flag High-Value Targets]

    E --> F[Permission Scan]
    F --> F1[Find World-Writable Files]
    F --> F2[Find World-Writable Directories]

    F --> G[Cron Job Scan]
    G --> G1[Enumerate Cron Jobs]
    G --> G2[Detect Writable Cron Files / Scripts]

    G --> H[Service Scan]
    H --> H1[Enumerate systemd Services]
    H --> H2[Check Writable Service Files]

    H --> I[Kernel Vulnerability Check]
    I --> I1[Compare Kernel Version]
    I1 --> I2[Flag Potential CVE Exposure]

    I --> J[Generate Report]
    J --> K[Write to reports/report.txt]
    K --> L[End]


### Run the Tool

```bash
python3 main.py
```
### Output

- Console status messages during execution  
- Detailed report saved to:

```text
reports/report.txt
```
## 🧠 What This Tool Does

The toolkit identifies common Linux privilege escalation vectors, including:

---

## 🖥️ System Information

Collects:

- Current user  
- UID and group membership  
- OS and kernel version  

Used to:

- Identify weak or interesting group memberships  
- Match kernel versions against known CVEs  

---

## 🔐 SUID / SGID Binary Enumeration

- Finds binaries with the **SUID** bit set  
- Cross-references results against **GTFOBins**

**Why this matters:**

Many legitimate binaries can be abused to spawn root shells when misconfigured.

---

## 🧱 Weak File & Directory Permissions

Detects:

- World-writable files  
- World-writable directories  

**Why this matters:**

Writable system or service files often lead directly to root access.

---

## ⏱️ Cron Job Misconfigurations

Identifies:

- Writable cron files  
- Writable scripts executed by cron  

**Why this matters:**

- Cron jobs commonly run as root  
- Writable cron scripts often result in guaranteed privilege escalation

---

## 🔧 Misconfigured Services

- Enumerates `systemd` services  
- Identifies writable service files or unsafe service configurations

---

## 🧬 Kernel Vulnerability Check

- Detects the running kernel version  
- Flags outdated kernels likely vulnerable to known privilege escalation exploits
---
## 📄 Sample Report Output

```text
============================================================
System Information
============================================================
  User: www-data
  UID: 33
  Groups: [33]
  OS: Linux-5.4.0-148-generic-x86_64-with-glibc2.31
  Kernel: 5.4.0-148-generic

============================================================
SUID / SGID Binaries
============================================================
  [HIGH] /usr/bin/find (GTFOBins candidate)
  [HIGH] /usr/bin/vim.basic (GTFOBins candidate)

============================================================
Cron Job Vulnerabilities
============================================================
  [HIGH] Writable cron script: /etc/cron.d/backup
```
---
## 📘 GTFOBins Integration

The file:

```text
data/gtfo_bins.txt
```
Contains a curated list of binaries known to be exploitable when **SUID-enabled**.
### Example

```text
bash
python3
find
vim
tar
env
systemctl
```
This allows fast identification of **high-value SUID targets**.

---

## ⚠️ Legal Disclaimer

This tool is intended **only** for:

- Authorized penetration testing  
- Security auditing  
- Educational use  
- CTF environments  

🚫 **Do NOT** run this tool on systems you do not own or have **explicit permission** to test.

The author assumes **no liability** for misuse.

---
## 🛠️ Roadmap / Ideas

- JSON / HTML report output  
- CVE auto-mapping for kernel versions  
- Parallel scanning  
- Severity scoring  
- MITRE ATT&CK tagging  
- Stealth / fast modes  

---

## 🤝 Inspiration

Inspired by:

- **linpeas**  
- **linux-exploit-suggester**  
- **lse.sh**  

…but designed to be **simpler**, **modular**, and **readable**.

---

## ⭐ Final Notes

This project is ideal for:

- Learning Linux privilege escalation  
- Practicing post-exploitation enumeration  
- Building custom red-team tooling  
- Defensive security audits

