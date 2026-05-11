# Advanced Network Discovery & Enumeration Tool

A professional cybersecurity-focused network discovery and enumeration tool built using Python, Scapy, Tkinter, Socket Programming, and Nmap integration.

This project performs real-time device discovery, port scanning, OS fingerprinting, and service enumeration through a clean graphical user interface.

---

# Features

- ARP-based Network Discovery
- Multi-threaded Fast Scanning
- Port Scanning & Enumeration
- OS Fingerprinting using Nmap
- Device Type Identification
- MAC Vendor Lookup
- Hostname Resolution
- CSV Export Functionality
- Interactive GUI using Tkinter
- Windows & Kali Linux Support
- Advanced Fingerprint Scanning

---

# Technologies Used

- Python
- Scapy
- Socket Programming
- Tkinter
- Python-Nmap
- Threading
- Netaddr

---

# Screenshots

## Main Dashboard

![Dashboard](screenshots/dashboard.png)

---

## Scan Results

![Scan Results](screenshots/scanned_results.png)

---

## Advanced Fingerprint Scan

![Fingerprint](screenshots/adv_results.png)

---

# Project Structure

```bash
advanced-network-discovery-tool/
│
├── main.py
├── scanner.py
├── port_scanner.py
├── nmap_deep_scan.py
├── utils.py
├── exporter.py
├── device_identifier.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── dashboard.png
    ├── scan_results.png
    └── fingerprint_scan.png
```

# Installation

## Clone Repository

```bash
git clone https://github.com/yashraj-lgtm/advanced-network-discovery-tool.git
```

```bash
cd advanced-network-discovery-tool
```

---

# Install Dependencies

## Windows

```bash
pip install -r requirements.txt
```

---

## Kali Linux / Linux

```bash
sudo python3 -m pip install -r requirements.txt --break-system-packages
```

---

# Run the Tool

## Windows

```bash
python main.py
```

---

## Kali Linux

```bash
sudo python3 main.py
```

---

# Advanced Fingerprint Scan

The project integrates Nmap-based deep scanning to perform:

- OS Detection
- Service Enumeration
- Port Service Identification
- Version Detection

---

# Educational Purpose

This project is developed strictly for:

- Cybersecurity Learning
- Network Enumeration Practice
- SOC Analyst Skill Development
- Ethical Hacking Labs

Do NOT use this tool on unauthorized networks.

---

# Future Improvements

- Vulnerability Detection
- Live Device Monitoring
- CVE Mapping
- Dark/Light Themes
- Packet Sniffing Integration
- SIEM Integration
- Real-time Alerts

---

# Author

Developed by Yashraj

Cybersecurity Enthusiast | SOC Aspirant | Python Developer