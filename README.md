<h1 align="center">🦉 OConvertX</h1>

<p align="center"><b>Advanced Data Encoder / Decoder Suite</b><br/>
Hex · Base64/32/58/85/91 · URL · Classical ciphers · JWT · Hashing · History · Pipeline</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Category-OCore-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OConvertX/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — Use only on systems you own or have explicit written permission to test. Unauthorised use is illegal.

## 📌 Overview

OConvertX is a multi-format data conversion workbench for encoding, decoding, and analysing text and binary payloads. It covers classical ciphers, modern encodings, and crypto helpers in one interactive suite so analysts can transform evidence without chaining many one-off utilities. Built for defensive forensics and CTF-style investigation on OwlSec systems.

## ✨ Features

- Bidirectional conversions across Hex, Binary, ASCII, Base64/32/58/85/91, URL, HTML entities, and Quoted-Printable
- Classical and puzzle ciphers: ROT13/47, Caesar, Morse, Braille, Bacon, Atbash, and Vigenère
- JWT decode, Unicode escape, and Punycode helpers for token and IDN inspection
- Crypto-oriented transforms alongside general text↔binary analysis utilities
- Interactive GUI workflow suited to rapid encode/decode experimentation
- Designed as the broad conversion suite (complementary to OEncode's CLI chain engine)
- **Every character comes back** — binary works on UTF-8 bytes, ciphers leave letters outside A–Z alone, Bacon keeps the words apart, Braille writes digits with the number sign
- **Time conversions name the time zone** and recognise milliseconds

## ⚙️ Requirements

- **Linux** with a desktop session (GUI)
- **Python 3.8+** with `tkinter` (standard library; on some distributions install the `python3-tk` package)

## 📥 Install

```bash
git clone https://github.com/owlsecx/OConvertX.git
cd OConvertX
pip install .          # installs the `OConvertX` command
# or run it without installing:
python3 -m oconvertx
```

## 🚀 Usage

```bash
OConvertX        # open the GUI

# without installing:
python3 -m oconvertx
```

## 🗂️ Project layout

A Python package (`oconvertx/`): `deps`, `constants`, `engine`, `registry`, `tooltip`, `gui` and `entry_point`.

---

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OConvertX/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
