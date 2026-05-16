# Browser Forensics and Web Artifact Gathering Tool

A Python-based digital forensics tool designed to extract, analyze, and visualize browser artifacts such as history, cookies, downloads, cache, and extensions. The tool provides a graphical interface for investigation and reporting of user browser activity.

---

## Overview

This tool is built for cybersecurity and digital forensics purposes. It collects browser artifacts, processes them, stores structured data locally, and presents it through an interactive GUI dashboard.

It supports analysis of multiple browser components and generates a unified view of user activity over time.

---

## Features

- Browser history extraction and analysis
- Cookies parsing and inspection
- Downloads tracking and monitoring
- Browser cache analysis
- Extensions analysis
- Threat detection module (basic rule-based analysis)
- Timeline generation of user activity
- Interactive GUI dashboard using PySide6
- Local database storage for processed artifacts

---

## Project Structure
/core
Contains core forensic analysis modules such as parsing history, cookies, cache, downloads, and extensions.

gui/
Contains PySide6 graphical user interface components and dashboards.

data/
Stores browser database files or extracted sample artifacts.

database/
Local database used to store processed and structured forensic data.

main.py
Entry point of the application.


---

## Installation

Clone the repository:

```bash
git clone https://github.com/OmarDLLFile/Digital-Forensics-And-Web-Artficat-Gathering-Tool.git

cd Digital-Forensics-And-Web-Artficat-Gathering-Tool

python3 -m venv venv
source venv/bin/activate

pip install PySide6 pandas matplotlib requests cryptography
```
## Running The Tool

```bash
python3 main.py
```
