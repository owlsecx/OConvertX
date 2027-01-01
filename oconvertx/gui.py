from __future__ import annotations
from .deps import Callable, Dict, List, Optional, Path, base64, configparser, csv, datetime, filedialog, json, messagebox, re, scrolledtext, tk, ttk
from .constants import ASCII_OWL, BG, BL, BORDER, BORDER2, CFG_FILE, CY, DEV, DM, DM2, FONT_BOLD, FONT_LABEL, FONT_MONO, FONT_MONO_S, FONT_SMALL, FONT_SUB, GR, MG, OR, PINK, RD, SB, SB2, SES_FILE, SITE, TEAL, TOOL_NAME, VERSION, WH, YEAR, YL
from .registry import CONVERSIONS, CONV_GROUPS, CONV_LABELS, CONV_MAP
from .tooltip import Tooltip

# ═══════════════════════════════════════════════════════════════
#  MAIN APPLICATION
# ═══════════════════════════════════════════════════════════════

class OConvertX(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title(f"{TOOL_NAME}  —  Advanced Data Encoder / Decoder  ·  {SITE}")
        self.geometry("1360x860")
        self.minsize(1100, 700)
        self.configure(bg=BG)

        self._history:    List[Dict]        = []
        self._favorites:  List[str]         = []
        self._chain:      List[str]         = []
        self._cfg = configparser.ConfigParser()

        self._load_config()
        self._setup_styles()
        self._build_ui()
        self._hist_rows = {}          # row of the history table -> its record
        self._load_session()
        self._bind_shortcuts()

    # ─── CONFIG ──────────────────────────────────────────────
    def _load_config(self):
        if CFG_FILE.exists():
            self._cfg.read(CFG_FILE)
        if not self._cfg.has_section("favorites"):
            self._cfg.add_section("favorites")
        favs = self._cfg.get("favorites", "list", fallback="")
        self._favorites = [f for f in favs.split("|") if f in CONV_LABELS]

    def _save_config(self):
        self._cfg.set("favorites", "list", "|".join(self._favorites))
        with open(CFG_FILE, "w") as f:
            self._cfg.write(f)

    def _load_session(self):
        if SES_FILE.exists():
            try:
                data = json.loads(SES_FILE.read_text(encoding="utf-8"))
                self._history = data.get("history", [])
                for rec in self._history:
                    self._hist_rows[self._hist_tree.insert("", "end",
                        values=(rec["ts"], rec["method"],
                                rec["input"][:60] + ("…" if len(rec["input"]) > 60 else ""),
                                rec["output"][:60] + ("…" if len(rec["output"]) > 60 else "")))] = rec
                method = data.get("last_method", CONV_LABELS[0])
                if method in CONV_LABELS:
                    self._v_conv.set(method)
                    self._on_conv_select()
            except Exception:
                pass

    def _save_session(self):
        try:
            data = {
                "history":     self._history[-500:],
                "last_method": self._v_conv.get(),
            }
            SES_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        except Exception:
            pass

    # ─── STYLES ──────────────────────────────────────────────
    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TNotebook",       background=BG,  borderwidth=0)
        style.configure("TNotebook.Tab",   background=SB2, foreground=DM,
                         font=FONT_BOLD, padding=[16, 7], borderwidth=0)
        style.map("TNotebook.Tab",
                  background=[("selected", BG)],
                  foreground=[("selected", CY)])

        style.configure("OWL.TCombobox",
                         fieldbackground=BG, background=SB,
                         foreground=WH, selectbackground=BORDER,
                         selectforeground=CY, arrowcolor=CY)

        style.configure("Hist.Treeview",
                         background=BG, foreground=WH,
                         fieldbackground=BG, rowheight=24,
                         font=FONT_MONO_S)
        style.configure("Hist.Treeview.Heading",
                         background=SB2, foreground=YL,
                         font=FONT_BOLD, relief="flat")
        style.map("Hist.Treeview",
                  background=[("selected", BORDER)],
                  foreground=[("selected", CY)])

        style.configure("Chain.Treeview",
                         background=BG, foreground=WH,
                         fieldbackground=BG, rowheight=22,
                         font=FONT_MONO_S)
        style.configure("Chain.Treeview.Heading",
                         background=SB2, foreground=MG,
                         font=FONT_BOLD, relief="flat")

    # ─── UI BUILD ────────────────────────────────────────────
    def _build_ui(self):
        self._build_header()
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True)
        self._build_sidebar(body)
        tk.Frame(body, bg=BORDER, width=1).pack(side="left", fill="y")
        self._build_main(body)
        self._build_statusbar()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    # ─── HEADER ──────────────────────────────────────────────
    def _build_header(self):
        hdr = tk.Frame(self, bg=SB, height=68)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)

        lf = tk.Frame(hdr, bg=SB)
        lf.pack(side="left", padx=20, pady=10)
        tk.Label(lf, text=TOOL_NAME, font=("Consolas", 21, "bold"),
                 fg=CY, bg=SB).pack(side="left")
        tk.Label(lf, text=f"  Advanced Data Encoder / Decoder Suite  ·  {VERSION}",
                 font=FONT_SUB, fg=MG, bg=SB).pack(side="left", padx=4)

        rf = tk.Frame(hdr, bg=SB)
        rf.pack(side="right", padx=20)
        tk.Label(rf, text=f"{DEV}  ·  {SITE}  ·  {YEAR}",
                 font=FONT_SMALL, fg=DM2, bg=SB).pack(anchor="e")
        tk.Label(rf, text=f"{len(CONVERSIONS)} conversions  ·  OWL OS",
                 font=FONT_SMALL, fg=TEAL, bg=SB).pack(anchor="e")

        tk.Frame(self, bg=CY, height=2).pack(fill="x")

    # ─── SIDEBAR ─────────────────────────────────────────────
    def _build_sidebar(self, parent):
        sb = tk.Frame(parent, bg=SB, width=300)
        sb.pack(side="left", fill="y")
        sb.pack_propagate(False)

        # scroll canvas for sidebar
        canvas = tk.Canvas(sb, bg=SB, highlightthickness=0, bd=0)
        vsb    = tk.Scrollbar(sb, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        inner = tk.Frame(canvas, bg=SB)
        inner_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        def _resize(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
            canvas.itemconfig(inner_id, width=canvas.winfo_width())
        inner.bind("<Configure>", _resize)
        canvas.bind("<Configure>", _resize)

        # mouse-wheel scroll
        def _wheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _wheel)

        self._build_sidebar_content(inner)

    def _build_sidebar_content(self, sb):

        # ── SEARCH FILTER ──
        self._sec(sb, "SEARCH")
        sf = tk.Frame(sb, bg=SB)
        sf.pack(fill="x", padx=12, pady=4)
        self._v_search = tk.StringVar()
        self._v_search.trace_add("write", self._on_search_change)
        ent = tk.Entry(sf, textvariable=self._v_search, font=FONT_MONO_S,
                       bg=BG, fg=WH, insertbackground=CY,
                       relief="flat", bd=0,
                       highlightthickness=1, highlightbackground=BORDER,
                       highlightcolor=CY)
        ent.pack(fill="x", pady=2, ipady=4)
        Tooltip(ent, "Filter conversions by name")

        # ── CONVERSION SELECT ──
        self._sec(sb, "CONVERSION TYPE")
        sel = tk.Frame(sb, bg=SB)
        sel.pack(fill="x", padx=12, pady=4)

        self._v_conv = tk.StringVar(value=CONV_LABELS[0])
        self._conv_list_var = tk.Variable(value=CONV_LABELS)
        self._listbox = tk.Listbox(
            sel,
            listvariable=self._conv_list_var,
            font=FONT_MONO_S,
            bg=BG, fg=WH,
            selectbackground=BORDER2,
            selectforeground=CY,
            activestyle="none",
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground=BORDER,
            height=10,
        )
        self._listbox.pack(fill="x", pady=2)
        self._listbox.bind("<<ListboxSelect>>", self._on_listbox_select)
        lsb = tk.Scrollbar(sel, orient="vertical", command=self._listbox.yview)
        self._listbox.config(yscrollcommand=lsb.set)
        lsb.pack(side="right", fill="y")
        self._listbox.selection_set(0)

        # ── QUICK GROUPS ──
        self._sec(sb, "QUICK GROUPS")
        grp = tk.Frame(sb, bg=SB)
        grp.pack(fill="x", padx=12, pady=2)

        for group in CONV_GROUPS:
            first = CONV_GROUPS[group][0]
            self._make_btn(grp, group, DM,
                lambda lbl=first: self._quick_select(lbl)
            ).pack(fill="x", pady=1)

        # ── FAVORITES ──
        self._sec(sb, "FAVORITES")
        fav = tk.Frame(sb, bg=SB)
        fav.pack(fill="x", padx=12, pady=2)
        self._fav_frame = fav
        self._refresh_favorites()
        self._make_btn(fav, "★  Pin Current Method", YL,
                       self._pin_favorite).pack(fill="x", pady=1)

        # ── CHAIN PIPELINE ──
        self._sec(sb, "PIPELINE / CHAIN")
        ch = tk.Frame(sb, bg=SB)
        ch.pack(fill="x", padx=12, pady=2)
        self._make_btn(ch, "+  Add to Chain", BL, self._chain_add).pack(fill="x", pady=1)
        self._make_btn(ch, "▶  Run Chain",    GR, self._chain_run).pack(fill="x", pady=1)
        self._make_btn(ch, "✖  Clear Chain",  OR, self._chain_clear).pack(fill="x", pady=1)
        self._chain_lbl = tk.Label(ch, text="Chain: (empty)",
                                   font=FONT_SMALL, fg=DM, bg=SB,
                                   wraplength=250, justify="left")
        self._chain_lbl.pack(anchor="w", pady=2)

        # ── ACTIONS ──
        self._sec(sb, "ACTIONS")
        ac = tk.Frame(sb, bg=SB)
        ac.pack(fill="x", padx=12, pady=4)
        self._make_btn(ac, "▶  CONVERT  [F5]",          GR, self._on_convert).pack(fill="x", pady=2)
        self._make_btn(ac, "⇄  SWAP Input ↔ Output",    CY, self._on_swap).pack(fill="x", pady=2)
        self._make_btn(ac, "✖  CLEAR ALL  [F9]",        OR, self._on_clear).pack(fill="x", pady=2)

        # ── CLIPBOARD ──
        self._sec(sb, "CLIPBOARD")
        cl = tk.Frame(sb, bg=SB)
        cl.pack(fill="x", padx=12, pady=2)
        self._make_btn(cl, "📋  Paste & Auto-Detect",  DM, self._paste_input_auto).pack(fill="x", pady=2)
        self._make_btn(cl, "📋  Paste to Input",        DM, self._paste_input).pack(fill="x", pady=2)
        self._make_btn(cl, "📋  Copy Output",           DM, self._copy_output).pack(fill="x", pady=2)

        # ── LIVE STATS ──
        self._sec(sb, "LIVE STATS")
        st = tk.Frame(sb, bg=SB)
        st.pack(fill="x", padx=12, pady=2)
        self._stat_labels: Dict[str, tk.Label] = {}
        for key, label, col in [
            ("chars",    "Input chars",   WH),
            ("bytes",    "Input bytes",   CY),
            ("words",    "Input words",   YL),
            ("out_chars","Output chars",  GR),
            ("ratio",    "I/O ratio",     MG),
        ]:
            row = tk.Frame(st, bg=SB)
            row.pack(fill="x", pady=1)
            tk.Label(row, text=f"{label}:", font=FONT_SMALL,
                     fg=DM, bg=SB, width=14, anchor="w").pack(side="left")
            lbl = tk.Label(row, text="0", font=FONT_BOLD, fg=col, bg=SB)
            lbl.pack(side="left")
            self._stat_labels[key] = lbl

        # ── EXPORT ──
        self._sec(sb, "EXPORT HISTORY")
        exp = tk.Frame(sb, bg=SB)
        exp.pack(fill="x", padx=12, pady=2)
        self._make_btn(exp, "💾  Export JSON", DM, self._export_json).pack(fill="x", pady=2)
        self._make_btn(exp, "💾  Export TXT",  DM, self._export_txt).pack(fill="x", pady=2)
        self._make_btn(exp, "💾  Export CSV",  DM, self._export_csv).pack(fill="x", pady=2)
        self._make_btn(exp, "🗑   Clear History", OR, self._clear_history).pack(fill="x", pady=2)

    # ─── MAIN AREA ───────────────────────────────────────────
    def _build_main(self, parent):
        main = tk.Frame(parent, bg=BG)
        main.pack(side="left", fill="both", expand=True)

        self._nb = ttk.Notebook(main)
        self._nb.pack(fill="both", expand=True)

        t1 = tk.Frame(self._nb, bg=BG); self._nb.add(t1, text="  CONVERTER  ")
        t2 = tk.Frame(self._nb, bg=BG); self._nb.add(t2, text="  HISTORY  ")
        t3 = tk.Frame(self._nb, bg=BG); self._nb.add(t3, text="  PIPELINE  ")
        t4 = tk.Frame(self._nb, bg=BG); self._nb.add(t4, text="  REFERENCE  ")
        t5 = tk.Frame(self._nb, bg=BG); self._nb.add(t5, text="  ABOUT  ")

        self._build_converter_tab(t1)
        self._build_history_tab(t2)
        self._build_pipeline_tab(t3)
        self._build_reference_tab(t4)
        self._build_about_tab(t5)

    # ─── CONVERTER TAB ───────────────────────────────────────
    def _build_converter_tab(self, parent):
        top = tk.Frame(parent, bg=SB2, height=32)
        top.pack(fill="x")
        top.pack_propagate(False)
        self._method_lbl = tk.Label(
            top, text=f"+-- {CONV_LABELS[0]}",
            font=FONT_BOLD, fg=YL, bg=SB2, padx=14)
        self._method_lbl.pack(side="left", pady=5)

        # ── INPUT ──
        in_f = tk.Frame(parent, bg=BG)
        in_f.pack(fill="both", expand=True, padx=14, pady=(10, 4))

        ih = tk.Frame(in_f, bg=BG)
        ih.pack(fill="x")
        tk.Label(ih, text="INPUT", font=FONT_BOLD, fg=CY, bg=BG).pack(side="left")
        self._make_btn(ih, "Clear", DM,
                       lambda: (self._input.delete("1.0", "end"),
                                self._update_stats())).pack(side="right")
        self._make_btn(ih, "Load File", DM, self._load_file_to_input).pack(side="right", padx=4)

        self._input = scrolledtext.ScrolledText(
            in_f, font=FONT_MONO, bg=SB, fg=WH,
            insertbackground=CY, relief="flat",
            padx=10, pady=8, height=10,
            highlightthickness=1, highlightbackground=BORDER, highlightcolor=CY,
            undo=True,
        )
        self._input.pack(fill="both", expand=True, pady=(4, 0))
        self._input.bind("<KeyRelease>", lambda e: self._update_stats())
        self._input.bind("<Control-z>", lambda e: self._input.edit_undo())
        self._input.bind("<Control-y>", lambda e: self._input.edit_redo())

        # ── DIVIDER ──
        mid = tk.Frame(parent, bg=BG, height=42)
        mid.pack(fill="x", padx=14)
        mid.pack_propagate(False)
        tk.Frame(mid, bg=BORDER, height=1).pack(side="left", fill="x", expand=True, pady=21)
        self._make_btn(mid, "▼  CONVERT  ▼", GR, self._on_convert).pack(side="left", padx=12)
        tk.Frame(mid, bg=BORDER, height=1).pack(side="left", fill="x", expand=True, pady=21)

        # ── OUTPUT ──
        out_f = tk.Frame(parent, bg=BG)
        out_f.pack(fill="both", expand=True, padx=14, pady=(0, 12))

        oh = tk.Frame(out_f, bg=BG)
        oh.pack(fill="x")
        tk.Label(oh, text="OUTPUT", font=FONT_BOLD, fg=MG, bg=BG).pack(side="left")
        self._make_btn(oh, "📋 Copy",       DM, self._copy_output).pack(side="right")
        self._make_btn(oh, "↑ Use as Input", DM, self._on_swap).pack(side="right", padx=4)
        self._make_btn(oh, "💾 Save Output", DM, self._save_output_file).pack(side="right", padx=4)

        self._output = scrolledtext.ScrolledText(
            out_f, font=FONT_MONO, bg=SB, fg=GR,
            insertbackground=CY, relief="flat",
            padx=10, pady=8, height=10,
            highlightthickness=1, highlightbackground=BORDER, highlightcolor=MG,
            state="disabled",
        )
        self._output.pack(fill="both", expand=True, pady=(4, 0))
        self._output.tag_config("err",     foreground=RD)
        self._output.tag_config("ok",      foreground=GR)
        self._output.tag_config("warning", foreground=YL)
        self._output.tag_config("info",    foreground=CY)

    # ─── HISTORY TAB ─────────────────────────────────────────
    def _build_history_tab(self, parent):
        tb = tk.Frame(parent, bg=SB2, height=32)
        tb.pack(fill="x")
        tb.pack_propagate(False)
        tk.Label(tb, text="+-- CONVERSION HISTORY",
                 font=FONT_BOLD, fg=YL, bg=SB2, padx=14).pack(side="left", pady=5)

        # search bar
        sf = tk.Frame(parent, bg=BG)
        sf.pack(fill="x", padx=10, pady=4)
        tk.Label(sf, text="Filter:", font=FONT_SMALL, fg=DM, bg=BG).pack(side="left", padx=(0,4))
        self._v_hist_search = tk.StringVar()
        self._v_hist_search.trace_add("write", self._on_hist_search_change)
        ent = tk.Entry(sf, textvariable=self._v_hist_search, font=FONT_MONO_S,
                       bg=SB, fg=WH, insertbackground=CY, relief="flat",
                       highlightthickness=1, highlightbackground=BORDER)
        ent.pack(fill="x", expand=True, ipady=3)

        cols = ("ts", "method", "input_preview", "output_preview")
        self._hist_tree = ttk.Treeview(
            parent, columns=cols, show="headings", style="Hist.Treeview")
        for col, hdr, w in [("ts","Timestamp",130),("method","Method",200),
                              ("input_preview","Input preview",270),
                              ("output_preview","Output preview",270)]:
            self._hist_tree.heading(col, text=hdr,
                command=lambda c=col: self._sort_history(c))
            self._hist_tree.column(col, width=w, anchor="w")
        hsb = ttk.Scrollbar(parent, orient="horizontal", command=self._hist_tree.xview)
        vsb = ttk.Scrollbar(parent, orient="vertical",   command=self._hist_tree.yview)
        self._hist_tree.configure(xscrollcommand=hsb.set, yscrollcommand=vsb.set)
        self._hist_tree.pack(fill="both", expand=True)
        hsb.pack(fill="x")
        self._hist_tree.bind("<<TreeviewSelect>>", self._on_hist_select)
        self._hist_tree.bind("<Delete>", self._delete_hist_entry)

        det = tk.Frame(parent, bg=SB2)
        det.pack(fill="x")
        tk.Label(det, text="+-- SELECTED ENTRY",
                 font=FONT_BOLD, fg=YL, bg=SB2, padx=14).pack(anchor="w", pady=4)
        self._hist_detail = scrolledtext.ScrolledText(
            det, font=FONT_MONO_S, bg=BG, fg=WH,
            relief="flat", padx=10, pady=4, height=5,
            state="disabled")
        self._hist_detail.pack(fill="x", padx=10, pady=(0, 6))

        bf = tk.Frame(det, bg=SB2)
        bf.pack(padx=10, pady=(0, 6))
        self._make_btn(bf, "↑ Restore to Converter", CY, self._restore_hist_entry).pack(side="left", padx=4)
        self._make_btn(bf, "🗑 Delete Entry",         OR, self._delete_hist_entry).pack(side="left", padx=4)

    # ─── PIPELINE TAB ────────────────────────────────────────
    def _build_pipeline_tab(self, parent):
        tb = tk.Frame(parent, bg=SB2, height=32)
        tb.pack(fill="x")
        tb.pack_propagate(False)
        tk.Label(tb, text="+-- CONVERSION PIPELINE (CHAINING)",
                 font=FONT_BOLD, fg=MG, bg=SB2, padx=14).pack(side="left", pady=5)

        main = tk.Frame(parent, bg=BG)
        main.pack(fill="both", expand=True, padx=14, pady=10)

        left = tk.Frame(main, bg=BG)
        left.pack(side="left", fill="both", expand=True)

        tk.Label(left, text="PIPELINE STEPS", font=FONT_BOLD, fg=MG, bg=BG).pack(anchor="w")
        self._chain_tree = ttk.Treeview(
            left, columns=("step","method"), show="headings",
            style="Chain.Treeview", height=15)
        self._chain_tree.heading("step",   text="#")
        self._chain_tree.heading("method", text="Conversion Method")
        self._chain_tree.column("step",   width=40)
        self._chain_tree.column("method", width=280)
        self._chain_tree.pack(fill="both", expand=True, pady=4)

        bf = tk.Frame(left, bg=BG)
        bf.pack(fill="x")
        self._make_btn(bf, "▲ Move Up",   DM, self._chain_move_up).pack(side="left", padx=4)
        self._make_btn(bf, "▼ Move Down", DM, self._chain_move_down).pack(side="left", padx=4)
        self._make_btn(bf, "🗑 Remove",   OR, self._chain_remove_step).pack(side="left", padx=4)

        right = tk.Frame(main, bg=BG, width=420)
        right.pack(side="right", fill="y", padx=(14, 0))
        right.pack_propagate(False)

        tk.Label(right, text="INPUT", font=FONT_BOLD, fg=CY, bg=BG).pack(anchor="w")
        self._pipe_input = scrolledtext.ScrolledText(
            right, font=FONT_MONO_S, bg=SB, fg=WH,
            insertbackground=CY, relief="flat", padx=8, pady=6, height=8,
            highlightthickness=1, highlightbackground=BORDER, highlightcolor=CY)
        self._pipe_input.pack(fill="both", expand=True, pady=(2, 6))

        tk.Label(right, text="OUTPUT", font=FONT_BOLD, fg=GR, bg=BG).pack(anchor="w")
        self._pipe_output = scrolledtext.ScrolledText(
            right, font=FONT_MONO_S, bg=SB, fg=GR,
            insertbackground=CY, relief="flat", padx=8, pady=6, height=8,
            highlightthickness=1, highlightbackground=BORDER, highlightcolor=MG,
            state="disabled")
        self._pipe_output.pack(fill="both", expand=True, pady=(2, 0))

        self._make_btn(right, "▶  RUN PIPELINE", GR, self._chain_run).pack(fill="x", pady=6)

    # ─── REFERENCE TAB ───────────────────────────────────────
    def _build_reference_tab(self, parent):
        tb = tk.Frame(parent, bg=SB2, height=32)
        tb.pack(fill="x")
        tb.pack_propagate(False)
        tk.Label(tb, text="+-- CONVERSION REFERENCE",
                 font=FONT_BOLD, fg=YL, bg=SB2, padx=14).pack(side="left", pady=5)

        ref = scrolledtext.ScrolledText(
            parent, font=FONT_MONO_S, bg=BG, fg=WH,
            relief="flat", padx=16, pady=12, state="normal")
        ref.pack(fill="both", expand=True)

        ref.tag_config("head",    foreground=YL,  font=FONT_BOLD)
        ref.tag_config("method",  foreground=CY,  font=FONT_BOLD)
        ref.tag_config("example", foreground=DM)
        ref.tag_config("arrow",   foreground=MG)
        ref.tag_config("key",     foreground=PINK, font=FONT_BOLD)

        ref.insert("end", f"\n  {TOOL_NAME} {VERSION} — Quick Reference\n", "head")
        ref.insert("end", "  " + "═" * 65 + "\n\n", "example")

        examples = [
            ("TEXT ↔ HEX",    [("Hello",          "Text→Hex",     "48656c6c6f"),
                                ("48656c6c6f",     "Hex→Text",     "Hello")]),
            ("BASE ENCODE",   [("owlsec",          "Text→Base64",  "b3dsc2Vj"),
                                ("owlsec",          "Text→Base32",  "N53WY43FMM======"),
                                ("owlsec",          "Text→Base85",  "Z+C2SWn%")]),
            ("URL / HTML",    [("hello world!",    "Text→URL",     "hello%20world%21"),
                                ("<b>hi</b>",       "Text→HTML",    "&lt;b&gt;hi&lt;/b&gt;")]),
            ("CIPHER",        [("Hello",           "ROT13",        "Uryyb"),
                                ("Hello",           "Atbash",       "Svool"),
                                ("Hello",           "Caesar(13)",   "Uryyb")]),
            ("TEXT ↔ MORSE",  [("SOS",             "Text→Morse",   "... --- ..."),
                                ("... --- ...",     "Morse→Text",   "SOS")]),
            ("NUM CONVERT",   [("255",             "Dec→Hex",      "FF"),
                                ("FF",              "Hex→Dec",      "255"),
                                ("255",             "Dec→Bin",      "11111111")]),
            ("HASH",          [("hello",           "MD5",          "5d41402abc4b2a76b9719d911017c592"),
                                ("hello",           "SHA-256",      "2cf24dba5f...")]),
        ]
        for group, items in examples:
            ref.insert("end", f"  {group}\n", "head")
            ref.insert("end", "  " + "─" * 62 + "\n", "example")
            for inp, label, out in items:
                ref.insert("end", f"  {label:<28}", "method")
                ref.insert("end", f"  {inp}  →  ", "example")
                ref.insert("end", f"{out}\n", "arrow")
            ref.insert("end", "\n")

        ref.insert("end", "\n  KEYBOARD SHORTCUTS\n", "head")
        ref.insert("end", "  " + "─" * 62 + "\n", "example")
        shortcuts = [
            ("F5",        "Convert"),
            ("F9",        "Clear All"),
            ("Ctrl+S",    "Swap Input ↔ Output"),
            ("Ctrl+C",    "Copy Output"),
            ("Ctrl+V",    "Paste to Input"),
            ("Ctrl+L",    "Load File"),
            ("Ctrl+E",    "Export JSON History"),
            ("Ctrl+F",    "Focus Search Filter"),
        ]
        for key, action in shortcuts:
            ref.insert("end", f"  {key:<14}", "key")
            ref.insert("end", f"  {action}\n", "example")

        ref.config(state="disabled")

    # ─── ABOUT TAB ───────────────────────────────────────────
    def _build_about_tab(self, parent):
        f = tk.Frame(parent, bg=BG)
        f.pack(expand=True)
        tk.Label(f, text=ASCII_OWL,
                 font=("Consolas", 13), fg=CY, bg=BG,
                 justify="center").pack(pady=(30, 10))
        tk.Label(f, text=TOOL_NAME,
                 font=("Consolas", 30, "bold"), fg=CY, bg=BG).pack()
        tk.Label(f, text="Advanced Data Encoder / Decoder Suite",
                 font=FONT_SUB, fg=MG, bg=BG).pack(pady=4)
        tk.Label(f, text=f"Part of OUtils — OWL OS (Debian Linux)",
                 font=FONT_SMALL, fg=TEAL, bg=BG).pack(pady=2)

        tk.Frame(f, bg=BORDER, height=1, width=400).pack(pady=10)
        for label, val in [("Version", VERSION), ("Developer", DEV),
                             ("Website", SITE), ("Year", YEAR),
                             ("Conversions", str(len(CONVERSIONS))),
                             ("Platform", "OWL OS · Debian Linux")]:
            row = tk.Frame(f, bg=BG)
            row.pack(pady=2)
            tk.Label(row, text=f"{label}:", font=FONT_BOLD,
                     fg=DM, bg=BG, width=14, anchor="e").pack(side="left")
            tk.Label(row, text=val, font=FONT_LABEL,
                     fg=WH, bg=BG).pack(side="left")

        tk.Frame(f, bg=BORDER, height=1, width=400).pack(pady=10)
        tk.Label(f, text="GNU GPL-3.0 License — free for personal and commercial use.",
                 font=FONT_SMALL, fg=DM2, bg=BG).pack()
        tk.Label(f, text=f"© {YEAR} {DEV} · {SITE}",
                 font=FONT_SMALL, fg=DM2, bg=BG).pack()

    # ─── STATUS BAR ──────────────────────────────────────────
    def _build_statusbar(self):
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")
        bar = tk.Frame(self, bg=SB2, height=26)
        bar.pack(fill="x")
        bar.pack_propagate(False)

        self._dot = tk.Label(bar, text="●", font=FONT_SMALL, fg=GR, bg=SB2)
        self._dot.pack(side="left", padx=(10, 4))
        self._status_lbl = tk.Label(bar, text="Ready",
                                    font=FONT_SMALL, fg=DM, bg=SB2)
        self._status_lbl.pack(side="left")

        tk.Label(bar, text=f"{TOOL_NAME} {VERSION}  ·  {DEV}  ·  {SITE}",
                 font=FONT_SMALL, fg=BORDER, bg=SB2).pack(side="right", padx=10)

    # ─── HELPERS ─────────────────────────────────────────────
    def _sec(self, parent: tk.Widget, text: str):
        tk.Frame(parent, bg=BORDER, height=1).pack(fill="x", padx=10, pady=(10, 0))
        tk.Label(parent, text=f"+-- {text}",
                 font=FONT_BOLD, fg=YL, bg=SB, padx=10).pack(anchor="w", pady=(2, 1))

    def _make_btn(self, parent: tk.Widget, text: str, colour: str, cmd: Callable) -> tk.Button:
        btn = tk.Button(parent, text=text, font=FONT_BOLD,
                        fg=colour, bg=BG,
                        activeforeground=BG, activebackground=colour,
                        relief="flat", cursor="hand2",
                        bd=0, highlightthickness=1,
                        highlightbackground=BORDER, highlightcolor=colour,
                        padx=8, pady=5, command=cmd)
        btn.bind("<Enter>", lambda e: btn.config(bg=colour, fg=BG))
        btn.bind("<Leave>", lambda e: btn.config(bg=BG,     fg=colour))
        return btn

    def _set_status(self, text: str, col: str = DM):
        self._dot.config(fg=col)
        self._status_lbl.config(text=text, fg=col)
        self.after(6000, lambda: self._status_lbl.config(text="Ready", fg=DM))

    def _update_stats(self, out_text: Optional[str] = None):
        inp = self._input.get("1.0", "end").rstrip("\n")
        self._stat_labels["chars"].config(text=str(len(inp)))
        self._stat_labels["bytes"].config(text=str(len(inp.encode("utf-8"))))
        self._stat_labels["words"].config(text=str(len(inp.split())))
        out = out_text if out_text is not None else self._output.get("1.0","end").rstrip("\n")
        self._stat_labels["out_chars"].config(text=str(len(out)))
        if inp:
            ratio = round(len(out) / max(len(inp), 1), 2)
            self._stat_labels["ratio"].config(text=f"{ratio}x")
        else:
            self._stat_labels["ratio"].config(text="—")

    def _write_output(self, text: str, tag: str = "ok"):
        self._output.config(state="normal")
        self._output.delete("1.0", "end")
        self._output.insert("end", text, tag)
        self._output.config(state="disabled")

    # ─── KEYBOARD SHORTCUTS ──────────────────────────────────
    def _bind_shortcuts(self):
        self.bind("<F5>",       lambda e: self._on_convert())
        self.bind("<F9>",       lambda e: self._on_clear())
        self.bind("<Control-s>",lambda e: self._on_swap())
        self.bind("<Control-c>",lambda e: self._copy_output() if self._output_focused() else None)
        self.bind("<Control-v>",lambda e: self._paste_input() if self._input_focused() else None)
        self.bind("<Control-l>",lambda e: self._load_file_to_input())
        self.bind("<Control-e>",lambda e: self._export_json())
        self.bind("<Control-f>",lambda e: self._focus_search())

    def _output_focused(self) -> bool:
        return True  # allow anywhere

    def _input_focused(self) -> bool:
        return str(self.focus_get()) != str(self._output)

    def _focus_search(self):
        self._nb.select(0)

    # ─── SELECTION / SEARCH ──────────────────────────────────
    def _on_conv_select(self, *_):
        label = self._v_conv.get()
        self._method_lbl.config(text=f"+-- {label}")

    def _on_listbox_select(self, *_):
        sel = self._listbox.curselection()
        if not sel:
            return
        label = self._listbox.get(sel[0])
        if label in CONV_MAP:
            self._v_conv.set(label)
            self._method_lbl.config(text=f"+-- {label}")

    def _quick_select(self, label: str):
        self._v_conv.set(label)
        self._method_lbl.config(text=f"+-- {label}")
        if label in CONV_LABELS:
            idx = CONV_LABELS.index(label)
            # update listbox to show filtered or full list
            items = list(self._listbox.get(0, "end"))
            if label in items:
                lbidx = items.index(label)
                self._listbox.selection_clear(0, "end")
                self._listbox.selection_set(lbidx)
                self._listbox.see(lbidx)

    def _on_search_change(self, *_):
        q = self._v_search.get().lower()
        filtered = [l for l in CONV_LABELS if q in l.lower()] if q else CONV_LABELS
        self._conv_list_var.set(filtered)

    # ─── MAIN ACTIONS ────────────────────────────────────────
    def _on_convert(self):
        inp    = self._input.get("1.0", "end").rstrip("\n")
        method = self._v_conv.get()
        fn     = CONV_MAP.get(method)

        if not inp.strip() and method not in ("Now (Unix Timestamp)", "Generate UUIDs", "Lorem Ipsum Generator"):
            self._set_status("Input is empty.", OR)
            return
        if not fn:
            self._set_status("Unknown method.", RD)
            return

        try:
            result = fn(inp)
            self._write_output(result, "ok")
            self._set_status(f"Done  —  {method}", GR)
            self._add_history(method, inp, result)
        except Exception as e:
            self._write_output(f"Error: {e}", "err")
            self._set_status(f"Error: {e}", RD)

        self._update_stats()

    def _on_swap(self):
        out = self._output.get("1.0", "end").rstrip("\n")
        if not out.strip():
            self._set_status("Output is empty — nothing to swap.", OR)
            return
        self._input.delete("1.0", "end")
        self._input.insert("end", out)
        self._output.config(state="normal")
        self._output.delete("1.0", "end")
        self._output.config(state="disabled")
        self._update_stats()
        self._set_status("Output moved to input.", CY)

    def _on_clear(self):
        self._input.delete("1.0", "end")
        self._output.config(state="normal")
        self._output.delete("1.0", "end")
        self._output.config(state="disabled")
        self._update_stats()
        self._set_status("Cleared.", DM)

    # ─── CLIPBOARD ───────────────────────────────────────────
    def _paste_input(self):
        try:
            clip = self.clipboard_get()
            self._input.delete("1.0", "end")
            self._input.insert("end", clip)
            self._update_stats()
            self._set_status("Pasted from clipboard.", CY)
        except Exception:
            self._set_status("Clipboard empty or unavailable.", OR)

    def _paste_input_auto(self):
        """Paste and attempt to auto-detect format."""
        try:
            clip = self.clipboard_get().strip()
        except Exception:
            self._set_status("Clipboard empty or unavailable.", OR)
            return
        detected = self._auto_detect(clip)
        self._input.delete("1.0", "end")
        self._input.insert("end", clip)
        self._update_stats()
        if detected:
            self._quick_select(detected)
            self._set_status(f"Pasted. Auto-detected: {detected}", CY)
        else:
            self._set_status("Pasted from clipboard.", CY)

    def _auto_detect(self, text: str) -> Optional[str]:
        """Heuristic format detection."""
        t = text.strip()
        if re.fullmatch(r"[01\s]+", t) and all(len(g) == 8 for g in t.split()):
            return "Binary → Text"
        if re.fullmatch(r"[0-9a-fA-F]+", t) and len(t) % 2 == 0:
            return "Hex   →  Text"
        try:
            base64.b64decode(t, validate=True)
            if re.fullmatch(r"[A-Za-z0-9+/=]+", t):
                return "Base64 → Text"
        except Exception:
            pass
        if re.search(r"\.\.\.|---|\.\.-", t):
            return "Morse →  Text"
        if t.startswith("{") or t.startswith("["):
            return "JSON Format / Pretty"
        if re.fullmatch(r"\d+", t):
            return "Unix → DateTime"
        if re.fullmatch(r"[\w.+-]+\.[\w]+", t):
            return "Text  →  Punycode"
        return None

    def _copy_output(self):
        out = self._output.get("1.0", "end").strip()
        if not out:
            self._set_status("Output is empty.", OR)
            return
        self.clipboard_clear()
        self.clipboard_append(out)
        self._set_status("Output copied to clipboard.", CY)

    # ─── FILE I/O ────────────────────────────────────────────
    def _load_file_to_input(self):
        fn = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt *.log *.json *.xml *.csv *.py *.js *.html"),
                       ("All files", "*.*")])
        if not fn:
            return
        try:
            text = Path(fn).read_text(encoding="utf-8", errors="replace")
            self._input.delete("1.0", "end")
            self._input.insert("end", text)
            self._update_stats()
            self._set_status(f"Loaded: {Path(fn).name}", GR)
        except Exception as e:
            self._set_status(f"Cannot read file: {e}", RD)

    def _save_output_file(self):
        out = self._output.get("1.0", "end").strip()
        if not out:
            self._set_status("Output is empty.", OR)
            return
        fn = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text", "*.txt"), ("All", "*.*")],
            initialfile=f"oconvertx_output_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        if not fn:
            return
        Path(fn).write_text(out, encoding="utf-8")
        self._set_status(f"Saved → {fn}", GR)

    # ─── HISTORY ─────────────────────────────────────────────
    def _add_history(self, method: str, inp: str, out: str):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = {"ts": ts, "method": method, "input": inp, "output": out}
        self._history.append(record)
        self._hist_rows[self._hist_tree.insert("", "end",
            values=(ts, method,
                    inp[:70] + ("…" if len(inp) > 70 else ""),
                    out[:70] + ("…" if len(out) > 70 else "")))] = record

    def _on_hist_search_change(self, *_):
        q = self._v_hist_search.get().lower()
        for item in self._hist_tree.get_children():
            self._hist_tree.delete(item)
        self._hist_rows.clear()
        for rec in self._history:
            if q in rec["method"].lower() or q in rec["input"].lower() or q in rec["output"].lower():
                self._hist_rows[self._hist_tree.insert("", "end",
                    values=(rec["ts"], rec["method"],
                            rec["input"][:70] + ("…" if len(rec["input"]) > 70 else ""),
                            rec["output"][:70] + ("…" if len(rec["output"]) > 70 else "")))] = rec

    def _sort_history(self, col: str):
        """Sort history treeview by column."""
        items = [(self._hist_tree.set(iid, col), iid) for iid in self._hist_tree.get_children()]
        items.sort(key=lambda x: x[0])
        for idx, (_, iid) in enumerate(items):
            self._hist_tree.move(iid, "", idx)

    def _on_hist_select(self, _):
        sel = self._hist_tree.selection()
        if not sel:
            return
        rec = self._hist_rows.get(sel[0])
        if rec is None:
            return
        self._hist_detail.config(state="normal")
        self._hist_detail.delete("1.0", "end")
        self._hist_detail.insert("end",
            f"[{rec['ts']}]  {rec['method']}\n"
            f"Input  : {rec['input'][:400]}\n"
            f"Output : {rec['output'][:400]}\n")
        self._hist_detail.config(state="disabled")

    def _restore_hist_entry(self):
        sel = self._hist_tree.selection()
        if not sel:
            return
        rec = self._hist_rows.get(sel[0])
        if rec is None:
            return
        self._input.delete("1.0", "end")
        self._input.insert("end", rec["input"])
        self._quick_select(rec["method"])
        self._nb.select(0)
        self._set_status(f"Restored: {rec['method']}", CY)

    def _delete_hist_entry(self, event=None):
        sel = self._hist_tree.selection()
        if not sel:
            return
        self._hist_tree.delete(sel[0])
        rec = self._hist_rows.pop(sel[0], None)
        self._history[:] = [r for r in self._history if r is not rec]

    # ─── FAVORITES ───────────────────────────────────────────
    def _refresh_favorites(self):
        for w in self._fav_frame.winfo_children():
            w.destroy()
        if not self._favorites:
            tk.Label(self._fav_frame, text="No favorites yet.",
                     font=FONT_SMALL, fg=DM2, bg=SB).pack(anchor="w")
        for fav in self._favorites[:8]:
            short = fav[:30] + ("…" if len(fav) > 30 else "")
            self._make_btn(self._fav_frame, f"★ {short}", YL,
                           lambda lbl=fav: self._quick_select(lbl)).pack(fill="x", pady=1)
        self._make_btn(self._fav_frame, "★  Pin Current Method", YL,
                       self._pin_favorite).pack(fill="x", pady=1)

    def _pin_favorite(self):
        method = self._v_conv.get()
        if method not in self._favorites:
            self._favorites.append(method)
            self._save_config()
            self._refresh_favorites()
            self._set_status(f"Pinned: {method}", YL)
        else:
            self._set_status("Already in favorites.", DM)

    # ─── PIPELINE / CHAIN ────────────────────────────────────
    def _chain_add(self):
        method = self._v_conv.get()
        self._chain.append(method)
        self._chain_tree.insert("", "end", values=(len(self._chain), method))
        self._chain_lbl.config(text=" → ".join(
            m[:20] for m in self._chain) or "(empty)")
        self._set_status(f"Added to chain: {method}", BL)

    def _chain_remove_step(self):
        sel = self._chain_tree.selection()
        if not sel:
            return
        idx = self._chain_tree.index(sel[0])
        self._chain_tree.delete(sel[0])
        if idx < len(self._chain):
            self._chain.pop(idx)
        self._renumber_chain()

    def _chain_move_up(self):
        sel = self._chain_tree.selection()
        if not sel:
            return
        iid = sel[0]
        idx = self._chain_tree.index(iid)
        if idx == 0:
            return
        self._chain_tree.move(iid, "", idx - 1)
        self._chain[idx], self._chain[idx - 1] = self._chain[idx - 1], self._chain[idx]
        self._renumber_chain()

    def _chain_move_down(self):
        sel = self._chain_tree.selection()
        if not sel:
            return
        iid = sel[0]
        idx = self._chain_tree.index(iid)
        children = self._chain_tree.get_children()
        if idx >= len(children) - 1:
            return
        self._chain_tree.move(iid, "", idx + 1)
        self._chain[idx], self._chain[idx + 1] = self._chain[idx + 1], self._chain[idx]
        self._renumber_chain()

    def _renumber_chain(self):
        for i, iid in enumerate(self._chain_tree.get_children()):
            self._chain_tree.set(iid, "step", i + 1)

    def _chain_clear(self):
        self._chain.clear()
        for iid in self._chain_tree.get_children():
            self._chain_tree.delete(iid)
        self._chain_lbl.config(text="Chain: (empty)")
        self._set_status("Chain cleared.", DM)

    def _chain_run(self):
        if not self._chain:
            self._set_status("Pipeline is empty. Add steps first.", OR)
            return
        # prefer pipeline tab's input if it has text
        pipe_inp = self._pipe_input.get("1.0", "end").rstrip("\n")
        conv_inp = self._input.get("1.0", "end").rstrip("\n")
        text = pipe_inp if pipe_inp.strip() else conv_inp
        if not text.strip():
            self._set_status("Input is empty.", OR)
            return
        errors = []
        for method in self._chain:
            fn = CONV_MAP.get(method)
            if not fn:
                errors.append(f"Unknown method: {method}")
                break
            try:
                text = fn(text)
            except Exception as e:
                errors.append(f"Error in '{method}': {e}")
                break
        # write to both outputs
        self._pipe_output.config(state="normal")
        self._pipe_output.delete("1.0", "end")
        if errors:
            self._pipe_output.insert("end", "\n".join(errors))
            self._set_status("Pipeline error.", RD)
        else:
            self._pipe_output.insert("end", text)
            self._write_output(text, "ok")
            self._set_status(f"Pipeline done — {len(self._chain)} steps.", GR)
            self._add_history(f"[PIPELINE] {' → '.join(self._chain[:3])}{'…' if len(self._chain)>3 else ''}",
                              conv_inp or pipe_inp, text)
        self._pipe_output.config(state="disabled")

    # ─── EXPORT ──────────────────────────────────────────────
    def _export_json(self):
        if not self._history:
            messagebox.showinfo(TOOL_NAME, "No history to export.")
            return
        fn = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON", "*.json")],
            initialfile=f"oconvertx_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        if not fn:
            return
        with open(fn, "w", encoding="utf-8") as f:
            json.dump({"tool": TOOL_NAME, "version": VERSION, "dev": DEV, "site": SITE,
                       "exported": datetime.now().isoformat(), "records": self._history},
                      f, indent=2, ensure_ascii=False)
        self._set_status(f"Exported JSON → {fn}", GR)

    def _export_txt(self):
        if not self._history:
            messagebox.showinfo(TOOL_NAME, "No history to export.")
            return
        fn = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text", "*.txt")],
            initialfile=f"oconvertx_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        if not fn:
            return
        with open(fn, "w", encoding="utf-8") as f:
            f.write(f"{TOOL_NAME} {VERSION}  —  {DEV}  ·  {SITE}\n")
            f.write("=" * 70 + "\n\n")
            for r in self._history:
                f.write(f"[{r['ts']}]  {r['method']}\n")
                f.write(f"Input  : {r['input']}\n")
                f.write(f"Output : {r['output']}\n\n")
        self._set_status(f"Exported TXT → {fn}", GR)

    def _export_csv(self):
        if not self._history:
            messagebox.showinfo(TOOL_NAME, "No history to export.")
            return
        fn = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV", "*.csv")],
            initialfile=f"oconvertx_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
        if not fn:
            return
        with open(fn, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["ts", "method", "input", "output"])
            w.writeheader()
            w.writerows(self._history)
        self._set_status(f"Exported CSV → {fn}", GR)

    def _clear_history(self):
        if not messagebox.askyesno(TOOL_NAME, "Clear all conversion history?"):
            return
        self._history.clear()
        for item in self._hist_tree.get_children():
            self._hist_tree.delete(item)
        self._set_status("History cleared.", DM)

    # ─── WINDOW CLOSE ────────────────────────────────────────
    def _on_close(self):
        self._save_session()
        self._save_config()
        self.destroy()
