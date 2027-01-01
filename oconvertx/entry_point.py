import argparse
import signal
# ═══════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════

def main():
    _ap = argparse.ArgumentParser(prog="OConvertX", description="OConvertX desktop application.")
    _ap.add_argument("-V", "--version", action="version", version="OConvertX 2.0.0")
    _ap.parse_args()
    try:
        import tkinter
        from .gui import OConvertX
    except ImportError as e:
        raise SystemExit(f'OConvertX: cannot open the window, tkinter/X11 libraries are required ({e})')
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
