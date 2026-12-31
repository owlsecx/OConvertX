from .deps import Callable, Dict, List, Tuple
from .engine import ConvEngine

# ─── CONVERSION REGISTRY ─────────────────────────────────────
E = ConvEngine

CONVERSIONS: List[Tuple[str, str, Callable]] = [
    # (label, group, function)

    # TEXT ↔ HEX
    ("Text  →  Hex",              "TEXT ↔ HEX",      E.text_to_hex),
    ("Text  →  Hex (spaced)",     "TEXT ↔ HEX",      E.text_to_hex_spaced),
    ("Hex   →  Text",             "TEXT ↔ HEX",      E.hex_to_text),

    # TEXT ↔ BINARY
    ("Text  →  Binary",           "TEXT ↔ BINARY",   E.text_to_binary),
    ("Binary → Text",             "TEXT ↔ BINARY",   E.binary_to_text),

    # TEXT ↔ ASCII
    ("Text  →  ASCII Decimal",    "TEXT ↔ ASCII",    E.text_to_ascii),
    ("ASCII Decimal → Text",      "TEXT ↔ ASCII",    E.ascii_to_text),
    ("Text  →  Octal Codes",      "TEXT ↔ ASCII",    E.text_to_octal),
    ("Octal Codes → Text",        "TEXT ↔ ASCII",    E.octal_to_text),

    # BASE ENCODINGS
    ("Text  →  Base64",           "BASE ENCODE",     E.text_to_b64),
    ("Base64 → Text",             "BASE ENCODE",     E.b64_to_text),
    ("Text  →  Base64 URL-safe",  "BASE ENCODE",     E.text_to_b64url),
    ("Base64-URL → Text",         "BASE ENCODE",     E.b64url_to_text),
    ("Text  →  Base32",           "BASE ENCODE",     E.text_to_b32),
    ("Base32 → Text",             "BASE ENCODE",     E.b32_to_text),
    ("Text  →  Base85",           "BASE ENCODE",     E.text_to_b85),
    ("Base85 → Text",             "BASE ENCODE",     E.b85_to_text),
    ("Text  →  Base91",           "BASE ENCODE",     E.text_to_b91),
    ("Base91 → Text",             "BASE ENCODE",     E.b91_to_text),
    ("Text  →  Base58",           "BASE ENCODE",     E.text_to_b58),
    ("Base58 → Text",             "BASE ENCODE",     E.b58_to_text),

    # URL / HTML / UNICODE
    ("Text  →  URL Encode",       "URL / HTML",      E.text_to_url),
    ("URL   →  Text",             "URL / HTML",      E.url_to_text),
    ("Text  →  HTML Entities",    "URL / HTML",      E.text_to_html_entities),
    ("HTML Entities → Text",      "URL / HTML",      E.html_entities_to_text),
    ("Text  →  Unicode Escape",   "URL / HTML",      E.text_to_unicode_escape),
    ("Unicode Escape → Text",     "URL / HTML",      E.unicode_escape_to_text),
    ("Text  →  Punycode",         "URL / HTML",      E.text_to_punycode),
    ("Punycode → Text",           "URL / HTML",      E.punycode_to_text),
    ("Text  →  Quoted-Printable", "URL / HTML",      E.text_to_qp),
    ("Quoted-Printable → Text",   "URL / HTML",      E.qp_to_text),

    # CIPHERS
    ("ROT13",                     "CIPHER",          E.rot13),
    ("ROT47",                     "CIPHER",          E.rot47),
    ("Atbash",                    "CIPHER",          E.atbash),
    ("Caesar Encode (shift=13)",  "CIPHER",          lambda t: E.caesar_encode(t, 13)),
    ("Caesar Decode (shift=13)",  "CIPHER",          lambda t: E.caesar_decode(t, 13)),
    ("Caesar Bruteforce",         "CIPHER",          E.caesar_bruteforce),
    ("Vigenère Encode (key=key)", "CIPHER",          lambda t: E.vigenere_encode(t, "key")),
    ("Vigenère Decode (key=key)", "CIPHER",          lambda t: E.vigenere_decode(t, "key")),
    ("Bacon Cipher Encode",       "CIPHER",          E.text_to_bacon),
    ("Bacon Cipher Decode",       "CIPHER",          E.bacon_to_text),

    # MORSE / BRAILLE
    ("Text  →  Morse",            "TEXT ↔ MORSE",    E.text_to_morse),
    ("Morse →  Text",             "TEXT ↔ MORSE",    E.morse_to_text),
    ("Text  →  Braille",          "BRAILLE",         E.text_to_braille),
    ("Braille → Text",            "BRAILLE",         E.braille_to_text),
    ("Text  →  NATO Alphabet",    "NATO",            E.text_to_nato),

    # NUMBER CONVERSIONS
    ("Hex   →  Binary",           "NUM CONVERT",     E.hex_to_binary),
    ("Binary → Hex",              "NUM CONVERT",     E.binary_to_hex),
    ("Dec   →  Hex",              "NUM CONVERT",     E.num_dec_to_hex),
    ("Hex   →  Dec",              "NUM CONVERT",     E.num_hex_to_dec),
    ("Dec   →  Binary",           "NUM CONVERT",     E.num_dec_to_bin),
    ("Binary → Dec",              "NUM CONVERT",     E.num_bin_to_dec),
    ("Dec   →  Octal",            "NUM CONVERT",     E.num_dec_to_oct),
    ("Octal →  Dec",              "NUM CONVERT",     E.num_oct_to_dec),
    ("Dec → All Bases",           "NUM CONVERT",     E.base_n_convert),
    ("Hex Color → RGB/HSL",       "NUM CONVERT",     E.hex_to_rgb),

    # HASH / CRYPTO
    ("Hash All (MD5/SHA/CRC32)",  "HASH",            E.hash_all),
    ("HMAC-SHA256 (key=secret)",  "HASH",            lambda t: E.hmac_sha256(t, "secret")),
    ("CRC32",                     "HASH",            E.crc32),
    ("JWT Decode",                "HASH",            E.jwt_decode),

    # UTILITIES
    ("Unix → DateTime",           "UTILITIES",       E.unix_to_datetime),
    ("DateTime → Unix",           "UTILITIES",       E.datetime_to_unix),
    ("Now (Unix Timestamp)",      "UTILITIES",       E.now_unix),
    ("Generate UUIDs",            "UTILITIES",       E.gen_uuid),
    ("JSON Format / Pretty",      "UTILITIES",       E.json_format),
    ("JSON Minify",               "UTILITIES",       E.json_minify),
    ("Entropy Analysis",          "UTILITIES",       E.entropy_analysis),
    ("Regex Tester",              "UTILITIES",       E.regex_test),
    ("Diff Viewer",               "UTILITIES",       E.diff_text),
    ("Lorem Ipsum Generator",     "UTILITIES",       E.lorem_ipsum),
    ("IP / CIDR Info",            "UTILITIES",       E.ip_info),

    # STRING TRANSFORMS
    ("Reverse String",            "TRANSFORM",       E.reverse_string),
    ("Toggle Case",               "TRANSFORM",       E.toggle_case),
    ("To UPPERCASE",              "TRANSFORM",       E.to_upper),
    ("To lowercase",              "TRANSFORM",       E.to_lower),
    ("To Title Case",             "TRANSFORM",       E.to_title_case),
    ("To snake_case",             "TRANSFORM",       E.to_snake_case),
    ("To camelCase",              "TRANSFORM",       E.to_camel_case),
    ("To PascalCase",             "TRANSFORM",       E.to_pascal_case),
    ("To kebab-case",             "TRANSFORM",       E.to_kebab_case),
    ("Remove Whitespace",         "TRANSFORM",       E.remove_whitespace),
    ("Normalize Whitespace",      "TRANSFORM",       E.normalize_whitespace),

    # ANALYSE
    ("String Statistics",         "ANALYSE",         E.str_stats),
    ("Character Frequency",       "ANALYSE",         E.count_occurrences),
]

CONV_LABELS: List[str]              = [c[0] for c in CONVERSIONS]
CONV_MAP:    Dict[str, Callable]    = {c[0]: c[2] for c in CONVERSIONS}
CONV_GROUPS: Dict[str, List[str]]   = {}
for _lbl, _grp, _ in CONVERSIONS:
    CONV_GROUPS.setdefault(_grp, []).append(_lbl)
