<h1 align="center">🦉 OConvertX</h1>

<p align="center"><b>Advanced Data Encoder / Decoder Suite</b><br/>
Hex · Base64/32/58/85/91 · URL · Classical ciphers · JWT · Hashing · History · Pipeline</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Category-OCore-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Version-1.0-0a0a0a?style=flat-square&labelColor=b30000"/>
</p>

<p align="center"><a href="https://owlsec.org"><b>owlsec.org</b></a></p>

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

## 📦 Part of OwlSec Toolkit

275+ original security and privacy tools — [owlsec.org](https://owlsec.org).

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC — [GNU GPL-3.0](LICENSE).
