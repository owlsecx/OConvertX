#!/usr/bin/env python3
# ============================================================
#  Tool      : OConvertX — Advanced Data Encoder / Decoder Suite
#  Category  : OUtils / Data Conversion
#  Purpose   : Multi-format encoding, decoding, analysis & crypto
#  Developer : khaled.s.haddad
#  Website   : owlsec.org
#  Version   : v2.0.0
#  Year      : 2026
#  OS Target : OWL OS (Debian-based Linux)
# ============================================================
#
#  Conversions : Text ↔ Hex / Binary / ASCII / Base64 / Base32
#                Text ↔ Base85 / Base58 / Base91
#                Text ↔ URL Encode / HTML Entities
#                Text ↔ ROT13 / ROT47 / Caesar Cipher
#                Text ↔ Morse / Braille / Semaphore flags
#                Text ↔ Bacon Cipher / Atbash / Vigenère
#                Text ↔ JWT Decode / Unicode Escape
#                Text ↔ Punycode / Quoted-Printable
#                Hex ↔ Binary / Decimal / Octal / RGB Color
#                Number Base Converter (2–36)
#                Hash Generator (MD5/SHA1/SHA256/SHA512/SHA3)
#                HMAC Generator / CRC32
#                String Ops: Reverse / Case / Pad / Trim / Count
#                Regex Tester / Lorem Generator
#                IP / CIDR / Subnet Calculator
#                Unix Timestamp Converter
#                UUID Generator / QR Code ASCII Art
#                Diff Viewer / JSON Formatter / XML Formatter
#
#  Features   : Live statistics & entropy analysis
#               Per-tab conversion history with full record
#               Multi-conversion chaining (pipeline mode)
#               Favorite / pin conversions
#               Keyboard shortcuts for all major actions
#               Clipboard paste & copy with auto-detect format
#               Export history TXT / JSON / CSV
#               Search & filter history
#               Syntax highlighting in output
#               Tooltips on all controls
#               Full OWLSec dark theme + accent color picker
#               Responsive resizable layout
#               Session autosave / restore
#               Plugin-ready ConvEngine architecture
#
#  Requires   : Python 3.8+
#               tkinter (stdlib)
#               hashlib (stdlib)
#               hmac (stdlib)
#               zlib (stdlib)
#               uuid (stdlib)
#               ipaddress (stdlib)
#               difflib (stdlib)
#               json (stdlib)
#
# ============================================================

from .entry_point import main
