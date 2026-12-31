import signal
import tkinter

from .gui import OConvertX

# ═══════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════

def main():
    try:
        app = OConvertX()
    except tkinter.TclError as e:
        raise SystemExit(f"OConvertX: cannot open the window, a desktop session is required ({e})")
    pressed = []
    signal.signal(signal.SIGINT, lambda *_: pressed.append(1))

    def look():
        if pressed:
            app.report_callback_exception = lambda *_: None     # an open dialog ends with the window
            app.destroy()
        else:
            app.after(250, look)

    look()
    app.mainloop()
