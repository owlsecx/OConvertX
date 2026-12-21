from .deps import tk
from .constants import FONT_SMALL, WH

# ═══════════════════════════════════════════════════════════════
#  TOOLTIP HELPER
# ═══════════════════════════════════════════════════════════════

class Tooltip:
    def __init__(self, widget: tk.Widget, text: str):
        self._widget = widget
        self._text   = text
        self._tip    = None
        widget.bind("<Enter>", self._show)
        widget.bind("<Leave>", self._hide)
        widget.bind("<ButtonPress>", self._hide)

    def _show(self, event=None):
        x, y, _, _ = self._widget.bbox("insert") if hasattr(self._widget, "bbox") else (0, 0, 0, 0)
        x += self._widget.winfo_rootx() + 24
        y += self._widget.winfo_rooty() + 24
        self._tip = tk.Toplevel(self._widget)
        self._tip.wm_overrideredirect(True)
        self._tip.wm_geometry(f"+{x}+{y}")
        lbl = tk.Label(self._tip, text=self._text,
                       font=FONT_SMALL, bg="#1f2937", fg=WH,
                       relief="solid", bd=1, padx=6, pady=3)
        lbl.pack()

    def _hide(self, event=None):
        if self._tip:
            self._tip.destroy()
            self._tip = None
