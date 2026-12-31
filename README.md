<h1 align="center">🦉 OSupport</h1>

<p align="center"><b>Incident & System Reporting</b></p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Category-OCore-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OSupport/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — Use only on systems you own or have explicit written permission to test. Unauthorised use is illegal.

## 📌 Overview

OSupport is an incident and system-reporting tool that collects host and environment details into a structured report for support and triage. It gathers platform, resource and network information via psutil and can relay a report to a configured destination. It runs as a desktop application in the OWLSec theme.

---

## ✨ Features

- One-click collection of system and environment details (platform, resources, network)
- Uses psutil for live host metrics and socket information
- Incident-report composition for support and triage workflows
- Optional relay of reports to a configured endpoint (token/chat id via environment variables)
- Attachable screenshot/image support in the report
- Desktop UI in the OWLSec dark theme with an offline --self-test
- The description you write is part of the report; "delivered" is shown only when Telegram confirms it
- Reports that were not sent are saved in `~/.local/share/osupport/`, readable only by you

---

## ⚙️ Requirements

- **Linux** with a desktop session (GUI); `--self-test` needs no display
- **Python 3.8+** with `tkinter` (on some distributions install the `python3-tk` package), plus `psutil` and `requests`

## 📥 Install

```bash
git clone https://github.com/owlsecx/OSupport.git
cd OSupport
pip install .          # installs the `OSupport` command
# or run it without installing:
python3 -m osupport
```

## 🚀 Usage

```bash
OSupport                     # launch the GUI
OSupport --self-test         # offline self-test
OSupport --help

# without installing:
python3 -m osupport --help
```

## 🗂️ Project layout

A Python package (`osupport/`): `constants`, `deps`, `entry_point`, `gui`, `report`.

---

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OSupport/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
