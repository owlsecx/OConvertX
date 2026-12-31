from .deps import Dict, Path

# ─── CONFIG & PATHS ─────────────────────────────────────────
APP_DIR   = Path.home() / ".config" / "oconvertx"
CFG_FILE  = APP_DIR / "settings.ini"
SES_FILE  = APP_DIR / "session.json"
APP_DIR.mkdir(parents=True, exist_ok=True)

# ─── PALETTE ─────────────────────────────────────────────────
BG      = "#0d1117"
SB      = "#161b22"
SB2     = "#1c2128"
BORDER  = "#30363d"
BORDER2 = "#21262d"
CY      = "#39c5cf"
CY2     = "#56d4dd"
MG      = "#c678dd"
GR      = "#3fb950"
GR2     = "#4ac95f"
RD      = "#f85149"
YL      = "#e3b341"
OR      = "#d29922"
BL      = "#58a6ff"
BL2     = "#79b8ff"
DM      = "#8b949e"
DM2     = "#6e7681"
WH      = "#e6edf3"
WH2     = "#c9d1d9"
PINK    = "#ff7eb6"
TEAL    = "#1abc9c"

FONT_MONO   = ("Consolas", 10)
FONT_MONO_S = ("Consolas", 9)
FONT_MONO_L = ("Consolas", 12)
FONT_BOLD   = ("Consolas", 10, "bold")
FONT_LABEL  = ("Consolas", 10)
FONT_SMALL  = ("Consolas", 8)
FONT_BIG    = ("Consolas", 18, "bold")
FONT_TITLE  = ("Consolas", 22, "bold")
FONT_SUB    = ("Consolas", 11)

# ─── METADATA ────────────────────────────────────────────────
TOOL_NAME = "OConvertX"
VERSION   = "v2.0.0"
DEV       = "khaled.s.haddad"
SITE      = "owlsec.org"
YEAR      = "2026"

ASCII_OWL = """\
   /\\___/\\
  ( o   o )
  (  =^=  )
 /|       |\\
(_|_______|_)
  OWL  SEC"""

# ─── MORSE TABLE ─────────────────────────────────────────────
MORSE: Dict[str, str] = {
    'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....','I':'..','J':'.---',
    'K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-',
    'U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..',
    '0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.',
    '.':'.-.-.-',',':'--..--','?':'..--..','!':'-.-.--','/':'-..-.','(':'-.--.',')':'-.--.-',
    '&':'.-...', ':':'---...',';':'-.-.-.','=':'-...-','+':'.-.-.','_':'..--.-',
    '"':'.-..-.','$':'...-..-','@':'.--.-.', ' ':'/'
}
MORSE_INV: Dict[str, str] = {v: k for k, v in MORSE.items()}

# ─── BRAILLE TABLE (Grade 1) ─────────────────────────────────
BRAILLE: Dict[str, str] = {
    'a':'⠁','b':'⠃','c':'⠉','d':'⠙','e':'⠑','f':'⠋','g':'⠛','h':'⠓','i':'⠊','j':'⠚',
    'k':'⠅','l':'⠇','m':'⠍','n':'⠝','o':'⠕','p':'⠏','q':'⠟','r':'⠗','s':'⠎','t':'⠞',
    'u':'⠥','v':'⠧','w':'⠺','x':'⠭','y':'⠽','z':'⠵',
    ' ':'⠀','.':'⠲',',':'⠂','?':'⠦','!':'⠖',
}
BRAILLE_INV: Dict[str, str] = {v: k for k, v in BRAILLE.items()}
BRAILLE_NUMBER = '⠼'      # the letters a-j that follow are the digits 1-9 and 0
BRAILLE_LETTER = '⠰'      # ends a number in front of a letter a-j

# ─── BACON CIPHER ────────────────────────────────────────────
BACON: Dict[str, str] = {
    'A':'AAAAA','B':'AAAAB','C':'AAABA','D':'AAABB','E':'AABAA','F':'AABAB',
    'G':'AABBA','H':'AABBB','I':'ABAAA','J':'ABAAB','K':'ABABA','L':'ABABB',
    'M':'ABBAA','N':'ABBAB','O':'ABBBA','P':'ABBBB','Q':'BAAAA','R':'BAAAB',
    'S':'BAABA','T':'BAABB','U':'BABAA','V':'BABAB','W':'BABBA','X':'BABBB',
    'Y':'BBAAA','Z':'BBAAB',
}
BACON_INV: Dict[str, str] = {v: k for k, v in BACON.items()}

# ─── NATO ALPHABET ───────────────────────────────────────────
NATO: Dict[str, str] = {
    'A':'Alpha','B':'Bravo','C':'Charlie','D':'Delta','E':'Echo','F':'Foxtrot',
    'G':'Golf','H':'Hotel','I':'India','J':'Juliet','K':'Kilo','L':'Lima',
    'M':'Mike','N':'November','O':'Oscar','P':'Papa','Q':'Quebec','R':'Romeo',
    'S':'Sierra','T':'Tango','U':'Uniform','V':'Victor','W':'Whiskey','X':'X-ray',
    'Y':'Yankee','Z':'Zulu',
    '0':'Zero','1':'One','2':'Two','3':'Three','4':'Four',
    '5':'Five','6':'Six','7':'Seven','8':'Eight','9':'Nine',
}

# ─── LOREM IPSUM WORDS ───────────────────────────────────────
_LOREM_WORDS = (
    "lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod "
    "tempor incididunt ut labore et dolore magna aliqua enim ad minim veniam "
    "quis nostrud exercitation ullamco laboris nisi aliquip ex ea commodo "
    "consequat duis aute irure reprehenderit voluptate velit esse cillum "
    "fugiat nulla pariatur excepteur sint occaecat cupidatat non proident "
    "deserunt mollit anim id est laborum"
).split()
