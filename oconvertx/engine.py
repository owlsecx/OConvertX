from .deps import Dict, base64, binascii, codecs, datetime, difflib, hashlib, hmac, html, ipaddress, json, random, re, string, time, timezone, urllib, uuid, zlib
from .constants import BACON, BACON_INV, BRAILLE, BRAILLE_INV, BRAILLE_LETTER, BRAILLE_NUMBER, MORSE, MORSE_INV, NATO, _LOREM_WORDS

# ═══════════════════════════════════════════════════════════════
#  CONVERSION ENGINE  — pure static methods, no GUI deps
# ═══════════════════════════════════════════════════════════════

class ConvEngine:

    # ── TEXT ↔ HEX ──────────────────────────────────────────
    @staticmethod
    def text_to_hex(t: str) -> str:
        return binascii.hexlify(t.encode("utf-8")).decode()

    @staticmethod
    def hex_to_text(h: str) -> str:
        h = re.sub(r"\s+|0x", "", h)
        return binascii.unhexlify(h).decode("utf-8")

    @staticmethod
    def text_to_hex_spaced(t: str) -> str:
        return " ".join(f"{b:02x}" for b in t.encode("utf-8"))

    # ── TEXT ↔ BINARY ────────────────────────────────────────
    @staticmethod
    def text_to_binary(t: str) -> str:
        return " ".join(format(b, "08b") for b in t.encode("utf-8"))

    @staticmethod
    def binary_to_text(b: str) -> str:
        b = re.sub(r"\s+", "", b)
        if len(b) % 8:
            raise ValueError(f"Binary length {len(b)} is not a multiple of 8.")
        return bytes(int(b[i:i+8], 2) for i in range(0, len(b), 8)).decode("utf-8")

    # ── TEXT ↔ ASCII DECIMAL ─────────────────────────────────
    @staticmethod
    def text_to_ascii(t: str) -> str:
        return ", ".join(str(ord(c)) for c in t)

    @staticmethod
    def ascii_to_text(a: str) -> str:
        parts = re.split(r"[\s,;]+", a.strip())
        return "".join(chr(int(p)) for p in parts if p.isdigit())

    # ── TEXT ↔ OCTAL ─────────────────────────────────────────
    @staticmethod
    def text_to_octal(t: str) -> str:
        return " ".join(format(ord(c), "o") for c in t)

    @staticmethod
    def octal_to_text(o: str) -> str:
        parts = o.strip().split()
        return "".join(chr(int(p, 8)) for p in parts)

    # ── BASE64 ───────────────────────────────────────────────
    @staticmethod
    def text_to_b64(t: str) -> str:
        return base64.b64encode(t.encode("utf-8")).decode()

    @staticmethod
    def b64_to_text(b: str) -> str:
        padding = 4 - len(b.strip()) % 4
        if padding != 4:
            b += "=" * padding
        return base64.b64decode(b.strip()).decode("utf-8")

    @staticmethod
    def text_to_b64url(t: str) -> str:
        return base64.urlsafe_b64encode(t.encode("utf-8")).decode().rstrip("=")

    @staticmethod
    def b64url_to_text(b: str) -> str:
        b += "=" * (4 - len(b) % 4)
        return base64.urlsafe_b64decode(b).decode("utf-8")

    # ── BASE32 ───────────────────────────────────────────────
    @staticmethod
    def text_to_b32(t: str) -> str:
        return base64.b32encode(t.encode("utf-8")).decode()

    @staticmethod
    def b32_to_text(b: str) -> str:
        b = b.strip().upper()
        padding = 8 - len(b) % 8
        if padding != 8:
            b += "=" * padding
        return base64.b32decode(b).decode("utf-8")

    # ── BASE85 ───────────────────────────────────────────────
    @staticmethod
    def text_to_b85(t: str) -> str:
        return base64.b85encode(t.encode("utf-8")).decode()

    @staticmethod
    def b85_to_text(b: str) -> str:
        return base64.b85decode(b.strip()).decode("utf-8")

    # ── BASE91 ───────────────────────────────────────────────
    _B91_CHARS = ("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
                  "0123456789!#$%&()*+,./:;<=>?@[]^_`{|}~\"")

    @classmethod
    def text_to_b91(cls, t: str) -> str:
        data = t.encode("utf-8")
        b = n = 0
        out = []
        for byte in data:
            b |= byte << n
            n += 8
            if n > 13:
                v = b & 8191
                if v > 88:
                    b >>= 13; n -= 13
                else:
                    v = b & 16383
                    b >>= 14; n -= 14
                out.append(cls._B91_CHARS[v % 91])
                out.append(cls._B91_CHARS[v // 91])
        if n:
            out.append(cls._B91_CHARS[b % 91])
            if n > 7 or b > 90:
                out.append(cls._B91_CHARS[b // 91])
        return "".join(out)

    @classmethod
    def b91_to_text(cls, s: str) -> str:
        dec = {c: i for i, c in enumerate(cls._B91_CHARS)}
        v = -1
        b = n = 0
        out = bytearray()
        for ch in s:
            if ch not in dec:
                continue
            c = dec[ch]
            if v < 0:
                v = c
            else:
                v += c * 91
                b |= v << n
                n += 13 if (v & 8191) > 88 else 14
                while n > 7:
                    out.append(b & 255)
                    b >>= 8; n -= 8
                v = -1
        if v >= 0:
            out.append((b | v << n) & 255)
        return bytes(out).decode("utf-8")

    # ── BASE58 ───────────────────────────────────────────────
    _B58_CHARS = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

    @classmethod
    def text_to_b58(cls, t: str) -> str:
        data = t.encode("utf-8")
        num = int.from_bytes(data, "big")
        result = []
        while num:
            num, rem = divmod(num, 58)
            result.append(cls._B58_CHARS[rem])
        zeros = len(data) - len(data.lstrip(b"\x00"))
        return cls._B58_CHARS[0] * zeros + "".join(reversed(result))

    @classmethod
    def b58_to_text(cls, s: str) -> str:
        s = s.strip()
        num = 0
        for c in s:
            idx = cls._B58_CHARS.index(c)
            num = num * 58 + idx
        result = num.to_bytes((num.bit_length() + 7) // 8, "big") if num else b""
        zeros = len(s) - len(s.lstrip(cls._B58_CHARS[0]))
        return (b"\x00" * zeros + result).decode("utf-8")

    # ── URL ENCODE / HTML ────────────────────────────────────
    @staticmethod
    def text_to_url(t: str) -> str:
        return urllib.parse.quote(t, safe="")

    @staticmethod
    def url_to_text(u: str) -> str:
        return urllib.parse.unquote(u)

    @staticmethod
    def text_to_html_entities(t: str) -> str:
        return html.escape(t, quote=True)

    @staticmethod
    def html_entities_to_text(h: str) -> str:
        return html.unescape(h)

    # ── UNICODE ESCAPE ───────────────────────────────────────
    @staticmethod
    def text_to_unicode_escape(t: str) -> str:
        return t.encode("unicode_escape").decode("ascii")

    @staticmethod
    def unicode_escape_to_text(u: str) -> str:
        return u.encode("ascii").decode("unicode_escape")

    # ── PUNYCODE ─────────────────────────────────────────────
    @staticmethod
    def text_to_punycode(t: str) -> str:
        return t.encode("punycode").decode("ascii")

    @staticmethod
    def punycode_to_text(p: str) -> str:
        return p.encode("ascii").decode("punycode")

    # ── QUOTED-PRINTABLE ─────────────────────────────────────
    @staticmethod
    def text_to_qp(t: str) -> str:
        import quopri
        return quopri.encodestring(t.encode("utf-8")).decode("ascii")

    @staticmethod
    def qp_to_text(q: str) -> str:
        import quopri
        return quopri.decodestring(q.encode("ascii")).decode("utf-8")

    # ── CIPHERS ──────────────────────────────────────────────
    @staticmethod
    def rot13(t: str) -> str:
        return codecs.encode(t, "rot_13")

    @staticmethod
    def rot47(t: str) -> str:
        return "".join(chr(33 + (ord(c) - 33 + 47) % 94) if 33 <= ord(c) <= 126 else c for c in t)

    @staticmethod
    def atbash(t: str) -> str:
        result = []
        for c in t:
            if c.isascii() and c.isalpha():
                base = ord("A") if c.isupper() else ord("a")
                result.append(chr(base + 25 - (ord(c) - base)))
            else:
                result.append(c)
        return "".join(result)

    @staticmethod
    def caesar_encode(t: str, shift: int = 13) -> str:
        result = []
        for c in t:
            if c.isascii() and c.isalpha():
                base = ord("A") if c.isupper() else ord("a")
                result.append(chr((ord(c) - base + shift) % 26 + base))
            else:
                result.append(c)
        return "".join(result)

    @staticmethod
    def caesar_decode(t: str, shift: int = 13) -> str:
        return ConvEngine.caesar_encode(t, -shift)

    @staticmethod
    def caesar_bruteforce(t: str) -> str:
        lines = []
        for shift in range(1, 26):
            decoded = ConvEngine.caesar_decode(t, shift)
            lines.append(f"Shift {shift:2d}: {decoded}")
        return "\n".join(lines)

    @staticmethod
    def vigenere_encode(t: str, key: str = "key") -> str:
        key = key.upper()
        result = []
        ki = 0
        for c in t:
            if c.isascii() and c.isalpha():
                base = ord("A") if c.isupper() else ord("a")
                shift = ord(key[ki % len(key)]) - ord("A")
                result.append(chr((ord(c) - base + shift) % 26 + base))
                ki += 1
            else:
                result.append(c)
        return "".join(result)

    @staticmethod
    def vigenere_decode(t: str, key: str = "key") -> str:
        key = key.upper()
        result = []
        ki = 0
        for c in t:
            if c.isascii() and c.isalpha():
                base = ord("A") if c.isupper() else ord("a")
                shift = ord(key[ki % len(key)]) - ord("A")
                result.append(chr((ord(c) - base - shift) % 26 + base))
                ki += 1
            else:
                result.append(c)
        return "".join(result)

    # ── MORSE ───────────────────────────────────────────────
    @staticmethod
    def text_to_morse(t: str) -> str:
        return " ".join(MORSE.get(c.upper(), "?") for c in t)

    @staticmethod
    def morse_to_text(m: str) -> str:
        words = m.strip().split(" / ")
        return " ".join(
            "".join(MORSE_INV.get(tok, "?") for tok in w.strip().split() if tok)
            for w in words
        )

    # ── BRAILLE ─────────────────────────────────────────────
    @staticmethod
    def text_to_braille(t: str) -> str:
        out, number = [], False
        for c in t.lower():
            if c in "0123456789":
                if not number:
                    out.append(BRAILLE_NUMBER)
                out.append(BRAILLE["jabcdefghi"[int(c)]])
                number = True
                continue
            if number and c in "abcdefghij":
                out.append(BRAILLE_LETTER)
            number = False
            out.append(BRAILLE.get(c, c))
        return "".join(out)

    @staticmethod
    def braille_to_text(b: str) -> str:
        out, number = [], False
        for c in b:
            if c in (BRAILLE_NUMBER, BRAILLE_LETTER):
                number = c == BRAILLE_NUMBER
                continue
            letter = BRAILLE_INV.get(c, c)
            number = number and letter in tuple("abcdefghij")
            out.append(str("jabcdefghi".index(letter)) if number else letter)
        return "".join(out)

    # ── BACON CIPHER ────────────────────────────────────────
    @staticmethod
    def text_to_bacon(t: str) -> str:
        words = (" ".join(BACON[c.upper()] for c in w if c.isascii() and c.isalpha()) for w in t.split())
        return " / ".join(w for w in words if w)

    @staticmethod
    def bacon_to_text(b: str) -> str:
        return " ".join("".join(BACON_INV.get(tok, "?") for tok in w.split()) for w in b.upper().split("/"))

    # ── NATO ALPHABET ────────────────────────────────────────
    @staticmethod
    def text_to_nato(t: str) -> str:
        return " ".join(NATO.get(c.upper(), c) for c in t)

    # ── NUMBER CONVERSIONS ──────────────────────────────────
    @staticmethod
    def hex_to_binary(h: str) -> str:
        h = re.sub(r"\s+|0x", "", h)
        return bin(int(h, 16))[2:]

    @staticmethod
    def binary_to_hex(b: str) -> str:
        b = re.sub(r"\s+", "", b)
        return hex(int(b, 2))[2:].upper()

    @staticmethod
    def num_dec_to_hex(n: str) -> str:
        return format(int(n.strip()), "X")

    @staticmethod
    def num_hex_to_dec(h: str) -> str:
        return str(int(re.sub(r"\s+|0x", "", h), 16))

    @staticmethod
    def num_dec_to_bin(n: str) -> str:
        return format(int(n.strip()), "b")

    @staticmethod
    def num_bin_to_dec(b: str) -> str:
        return str(int(re.sub(r"\s+", "", b), 2))

    @staticmethod
    def num_dec_to_oct(n: str) -> str:
        return format(int(n.strip()), "o")

    @staticmethod
    def num_oct_to_dec(o: str) -> str:
        return str(int(o.strip(), 8))

    @staticmethod
    def base_n_convert(t: str) -> str:
        """Convert decimal to all common bases."""
        try:
            n = int(t.strip())
        except ValueError:
            raise ValueError("Input must be a decimal integer.")
        sign = "-" if n < 0 else ""
        lines = [
            f"Decimal  (10) : {n}",
            f"Hexadecimal   : {sign}0x{abs(n):X}",
            f"Octal     (8) : {sign}0o{abs(n):o}",
            f"Binary    (2) : {n:b}",
            f"Base 36       : {ConvEngine._to_base(n, 36).upper()}",
        ]
        return "\n".join(lines)

    @staticmethod
    def _to_base(num: int, base: int) -> str:
        if num == 0:
            return "0"
        digits = string.digits + string.ascii_lowercase
        result = []
        neg = num < 0
        num = abs(num)
        while num:
            num, rem = divmod(num, base)
            result.append(digits[rem])
        if neg:
            result.append("-")
        return "".join(reversed(result))

    # ── HEX → RGB COLOR ─────────────────────────────────────
    @staticmethod
    def hex_to_rgb(h: str) -> str:
        h = h.strip().lstrip("#")
        if len(h) == 3:
            h = "".join(c*2 for c in h)
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        return f"RGB  ({r}, {g}, {b})\nHSL  {ConvEngine._rgb_to_hsl(r,g,b)}\nHex  #{h.upper()}"

    @staticmethod
    def _rgb_to_hsl(r: int, g: int, b: int) -> str:
        r_, g_, b_ = r/255, g/255, b/255
        mx, mn = max(r_, g_, b_), min(r_, g_, b_)
        l = (mx + mn) / 2
        if mx == mn:
            h_ = s = 0.0
        else:
            d = mx - mn
            s = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
            if mx == r_:   h_ = (g_ - b_) / d + (6 if g_ < b_ else 0)
            elif mx == g_: h_ = (b_ - r_) / d + 2
            else:          h_ = (r_ - g_) / d + 4
            h_ /= 6
        return f"({round(h_*360)}°, {round(s*100)}%, {round(l*100)}%)"

    # ── HASH / HMAC / CRC ────────────────────────────────────
    @staticmethod
    def hash_all(t: str) -> str:
        data = t.encode("utf-8")
        lines = [
            f"MD5    : {hashlib.md5(data).hexdigest()}",
            f"SHA-1  : {hashlib.sha1(data).hexdigest()}",
            f"SHA-256: {hashlib.sha256(data).hexdigest()}",
            f"SHA-512: {hashlib.sha512(data).hexdigest()}",
            f"SHA3-256:{hashlib.sha3_256(data).hexdigest()}",
            f"CRC32  : {zlib.crc32(data) & 0xFFFFFFFF:08X}",
        ]
        return "\n".join(lines)

    @staticmethod
    def hmac_sha256(t: str, key: str = "secret") -> str:
        data  = t.encode("utf-8")
        k     = key.encode("utf-8")
        return hmac.new(k, data, hashlib.sha256).hexdigest()

    @staticmethod
    def crc32(t: str) -> str:
        val = zlib.crc32(t.encode("utf-8")) & 0xFFFFFFFF
        return f"CRC32: {val:08X}  ({val})"

    # ── JWT DECODE ───────────────────────────────────────────
    @staticmethod
    def jwt_decode(t: str) -> str:
        parts = t.strip().split(".")
        if len(parts) != 3:
            raise ValueError("Not a valid JWT (expected 3 parts).")
        result = []
        for i, part in enumerate(parts[:2]):
            pad = 4 - len(part) % 4
            part += "=" * (pad if pad != 4 else 0)
            try:
                decoded = json.loads(base64.urlsafe_b64decode(part).decode("utf-8"))
                label = "Header" if i == 0 else "Payload"
                result.append(f"── {label} ──\n{json.dumps(decoded, indent=2)}")
            except Exception:
                result.append(f"── Part {i} (raw) ──\n{part}")
        result.append("── Signature ──\n" + parts[2] + "\n[not verified — no secret provided]")
        return "\n\n".join(result)

    # ── IP / SUBNET ──────────────────────────────────────────
    @staticmethod
    def ip_info(t: str) -> str:
        t = t.strip()
        try:
            if "/" in t:
                net = ipaddress.ip_network(t, strict=False)
                ifc = ipaddress.ip_interface(t)
                lines = [
                    f"Network   : {net.network_address}",
                    f"Broadcast : {net.broadcast_address}",
                    f"Netmask   : {net.netmask}",
                    f"Wildcard  : {net.hostmask}",
                    f"Host addr : {ifc.ip}",
                    f"Prefix    : /{net.prefixlen}",
                    f"Hosts     : {net.num_addresses - 2 if net.version == 4 and net.prefixlen < 31 else net.num_addresses}",
                    f"Version   : IPv{net.version}",
                    f"Private   : {net.is_private}",
                ]
            else:
                addr = ipaddress.ip_address(t)
                packed = addr.packed
                lines = [
                    f"Address   : {addr}",
                    f"Version   : IPv{addr.version}",
                    f"Private   : {addr.is_private}",
                    f"Loopback  : {addr.is_loopback}",
                    f"Multicast : {addr.is_multicast}",
                    f"Hex       : {packed.hex()}",
                    f"Integer   : {int(addr)}",
                ]
            return "\n".join(lines)
        except ValueError as e:
            raise ValueError(f"Invalid IP/CIDR: {e}")

    # ── TIMESTAMP ────────────────────────────────────────────
    @staticmethod
    def unix_to_datetime(t: str) -> str:
        ts = float(t.strip())
        note = ""
        if abs(ts) >= 1e11:                      # seconds would be after the year 5138
            ts /= 1000
            note = "  (input read as milliseconds)"
        dt_utc = datetime.fromtimestamp(ts, tz=timezone.utc)
        dt_loc = datetime.fromtimestamp(ts)
        return (
            f"Unix      : {int(ts)}{note}\n"
            f"UTC       : {dt_utc.strftime('%Y-%m-%d %H:%M:%S UTC')}\n"
            f"Local     : {dt_loc.astimezone().strftime('%Y-%m-%d %H:%M:%S %Z')}\n"
            f"ISO 8601  : {dt_utc.isoformat()}"
        )

    @staticmethod
    def datetime_to_unix(t: str) -> str:
        t = t.strip()
        formats = [
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%d",
            "%d/%m/%Y %H:%M:%S",
            "%d/%m/%Y",
        ]
        for fmt in formats:
            try:
                dt = datetime.strptime(t, fmt)
                ts = int(dt.timestamp())
                utc = int(dt.replace(tzinfo=timezone.utc).timestamp())
                return (
                    f"Input     : {t}\n"
                    f"Read as local time ({dt.astimezone().strftime('%Z')})\n"
                    f"Unix      : {ts}\n"
                    f"Milliseconds: {ts * 1000}\n"
                    f"Read as UTC\n"
                    f"Unix      : {utc}\n"
                    f"Milliseconds: {utc * 1000}"
                )
            except ValueError:
                continue
        raise ValueError(f"Cannot parse datetime: {t!r}")

    @staticmethod
    def now_unix(_: str = "") -> str:
        now = time.time()
        return ConvEngine.unix_to_datetime(str(now))

    # ── UUID ─────────────────────────────────────────────────
    @staticmethod
    def gen_uuid(_: str = "") -> str:
        lines = [
            f"UUID v1 : {uuid.uuid1()}",
            f"UUID v4 : {uuid.uuid4()}",
            f"UUID v4 : {uuid.uuid4()}",
            f"UUID v4 : {uuid.uuid4()}",
        ]
        return "\n".join(lines)

    # ── JSON / XML FORMATTER ─────────────────────────────────
    @staticmethod
    def json_format(t: str) -> str:
        obj = json.loads(t.strip())
        return json.dumps(obj, indent=2, ensure_ascii=False)

    @staticmethod
    def json_minify(t: str) -> str:
        obj = json.loads(t.strip())
        return json.dumps(obj, separators=(",", ":"), ensure_ascii=False)

    # ── ENTROPY ANALYSIS ─────────────────────────────────────
    @staticmethod
    def entropy_analysis(t: str) -> str:
        if not t:
            raise ValueError("Input is empty.")
        import math
        freq: Dict[str, int] = {}
        for c in t:
            freq[c] = freq.get(c, 0) + 1
        total = len(t)
        entropy = -sum((count/total) * math.log2(count/total) for count in freq.values())
        top5 = sorted(freq.items(), key=lambda x: -x[1])[:5]
        lines = [
            f"Length         : {total}",
            f"Unique chars   : {len(freq)}",
            f"Shannon entropy: {entropy:.4f} bits/char",
            f"Max entropy    : {math.log2(len(freq)):.4f} bits/char",
            f"",
            f"Top 5 characters:",
        ]
        for char, count in top5:
            disp = repr(char) if char in ("\n", "\t", "\r", " ") else char
            pct  = count / total * 100
            bar  = "█" * int(pct / 2)
            lines.append(f"  {disp!s:<6} {count:4d} ({pct:5.1f}%)  {bar}")
        return "\n".join(lines)

    # ── STRING OPERATIONS ────────────────────────────────────
    @staticmethod
    def reverse_string(t: str) -> str:
        return t[::-1]

    @staticmethod
    def toggle_case(t: str) -> str:
        return t.swapcase()

    @staticmethod
    def to_upper(t: str) -> str:
        return t.upper()

    @staticmethod
    def to_lower(t: str) -> str:
        return t.lower()

    @staticmethod
    def to_title_case(t: str) -> str:
        return t.title()

    @staticmethod
    def to_snake_case(t: str) -> str:
        s = re.sub(r"[\s\-]+", "_", t)
        s = re.sub(r"([A-Z])", r"_\1", s).lstrip("_").lower()
        return re.sub(r"_+", "_", s)

    @staticmethod
    def to_camel_case(t: str) -> str:
        words = re.split(r"[\s_\-]+", t)
        return words[0].lower() + "".join(w.capitalize() for w in words[1:])

    @staticmethod
    def to_pascal_case(t: str) -> str:
        words = re.split(r"[\s_\-]+", t)
        return "".join(w.capitalize() for w in words)

    @staticmethod
    def to_kebab_case(t: str) -> str:
        s = re.sub(r"([A-Z])", r"-\1", t).lstrip("-").lower()
        return re.sub(r"[\s_]+", "-", s)

    @staticmethod
    def remove_whitespace(t: str) -> str:
        return re.sub(r"\s+", "", t)

    @staticmethod
    def normalize_whitespace(t: str) -> str:
        return re.sub(r"\s+", " ", t).strip()

    @staticmethod
    def count_occurrences(t: str) -> str:
        """Count every unique character with frequency."""
        if not t:
            raise ValueError("Input is empty.")
        freq: Dict[str, int] = {}
        for c in t:
            freq[c] = freq.get(c, 0) + 1
        lines = []
        for char, count in sorted(freq.items(), key=lambda x: -x[1]):
            disp = repr(char) if char in ("\n","\t","\r"," ") else char
            lines.append(f"{disp!s:<6} : {count}")
        return "\n".join(lines)

    @staticmethod
    def str_stats(t: str) -> str:
        chars   = len(t)
        words   = len(t.split())
        lines   = t.count("\n") + (1 if t else 0)
        unique  = len(set(t))
        bytes_  = len(t.encode("utf-8"))
        alpha   = sum(c.isalpha() for c in t)
        digits  = sum(c.isdigit() for c in t)
        spaces  = sum(c.isspace() for c in t)
        puncts  = sum(not c.isalnum() and not c.isspace() for c in t)
        return (
            f"Characters : {chars}\n"
            f"Words      : {words}\n"
            f"Lines      : {lines}\n"
            f"Unique chr : {unique}\n"
            f"UTF-8 bytes: {bytes_}\n"
            f"Alpha      : {alpha}\n"
            f"Digits     : {digits}\n"
            f"Spaces     : {spaces}\n"
            f"Punctuation: {puncts}"
        )

    # ── DIFF VIEWER ──────────────────────────────────────────
    @staticmethod
    def diff_text(t: str) -> str:
        """Expects two blocks separated by a line of '---'."""
        if "---" not in t:
            raise ValueError("Separate two texts with a line containing only '---'.")
        a_raw, _, b_raw = t.partition("---")
        a = a_raw.strip().splitlines(keepends=True)
        b = b_raw.strip().splitlines(keepends=True)
        result = list(difflib.unified_diff(a, b, fromfile="Text A", tofile="Text B", lineterm=""))
        return "\n".join(result) if result else "No differences found."

    # ── LOREM GENERATOR ──────────────────────────────────────
    @staticmethod
    def lorem_ipsum(t: str) -> str:
        try:
            n = int(t.strip()) if t.strip().isdigit() else 5
        except Exception:
            n = 5
        sentences = []
        for _ in range(n):
            length = random.randint(8, 18)
            words  = [random.choice(_LOREM_WORDS) for _ in range(length)]
            words[0] = words[0].capitalize()
            sentences.append(" ".join(words) + ".")
        return " ".join(sentences)

    # ── REGEX TESTER ─────────────────────────────────────────
    @staticmethod
    def regex_test(t: str) -> str:
        """
        Format: first line = regex pattern, remaining lines = test strings.
        Example:
          \\d+
          hello 42 world
          no digits here
        """
        lines = t.strip().splitlines()
        if len(lines) < 2:
            raise ValueError("First line: regex pattern. Remaining lines: test strings.")
        pattern = lines[0]
        try:
            rx = re.compile(pattern)
        except re.error as e:
            raise ValueError(f"Invalid regex: {e}")
        results = []
        for ln in lines[1:]:
            matches = rx.findall(ln)
            status  = "✔ MATCH" if matches else "✘ NO MATCH"
            result  = f"  matches: {matches}" if matches else ""
            results.append(f"{status}  |  {ln!r}{result}")
        return "\n".join(results)
