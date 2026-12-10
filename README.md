# 🦉 OConvertX

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0c10?style=flat-square"/>
  <img src="https://img.shields.io/badge/Category-OCore-blue?style=flat-square"/>
  <img src="https://img.shields.io/badge/License-Source_by_2027-red?style=flat-square"/>
  <img src="https://img.shields.io/badge/Part%20of-OwlSec%20Toolkit-7b5ea7?style=flat-square"/>
  <img src="https://img.shields.io/badge/Version-1.0-cyan?style=flat-square"/>
</p>

> **OConvertX** — Advanced Data Encoder / Decoder Suite

---

> ⚠️ **AUTHORISED USE ONLY** — Use only on systems you own or have explicit written permission to test. Unauthorised use is illegal.

---

## 📌 Overview

OConvertX is a multi-format data conversion workbench for encoding, decoding, and analysing text and binary payloads. It covers classical ciphers, modern encodings, and crypto helpers in one interactive suite so analysts can transform evidence without chaining many one-off utilities. Built for defensive forensics and CTF-style investigation on OwlSec systems.

---

## ✨ Features

- Bidirectional conversions across Hex, Binary, ASCII, Base64/32/58/85/91, URL, HTML entities, and Quoted-Printable
- Classical and puzzle ciphers: ROT13/47, Caesar, Morse, Braille, Bacon, Atbash, and Vigenère
- JWT decode, Unicode escape, and Punycode helpers for token and IDN inspection
- Crypto-oriented transforms alongside general text↔binary analysis utilities
- Interactive GUI workflow suited to rapid encode/decode experimentation
- Designed as the broad conversion suite (complementary to OEncode’s CLI chain engine)

---

## ⚙️ Requirements

- **Linux**
- **No Python installation needed** — runs as a standalone executable

---

## 🚀 Usage

```bash
./OConvertX
./OConvertX --help
```

---

## 📦 Part of OwlSec Toolkit

This tool is part of the **OwlSec** suite — a collection of 275+ security and privacy tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Owlsec LLC. All rights reserved — source will be published by 1 January 2027.

*Tools are distributed as pre-built executables until their source is published, by 1 January 2027 at the latest.*

---

## 🔍 Verification & Transparency

This tool is a pre-built executable until its source is published. These files let you see exactly what is inside it,
without the source:

- [`SBOM.cdx.json`](SBOM.cdx.json) — CycloneDX inventory: SHA-256 of this
  binary, bundled CPython version, and every bundled library with its exact
  version and license. Feed it to Grype, Trivy or Dependency-Track to audit
  our dependencies for CVEs yourself.
- [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md) — the full license text
  of every third-party component, extracted from this binary.

**No telemetry, no analytics, no licence check-in.** This tool does not phone
home. Verify that claim yourself:

```bash
sudo strace -f -e trace=network ./OConvertX --help   # watch every network call
firejail --net=none ./OConvertX --help               # deny the network entirely
```

Release signing, GPL compliance and vulnerability reporting:
[**TRUST.md**](https://github.com/owlsecx/owl-os/blob/main/TRUST.md)
