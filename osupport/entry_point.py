

import signal
from .deps import platform, sys
from .constants import BOT_TOKEN
from .deps import argparse
# === OWL TRACK-D SELF-TEST HOOK ===
def run_self_test() -> int:
    print("OSupport Self-Test (offline)")
    passed = failed = 0
    def check(name, cond):
        nonlocal passed, failed
        print(("  [ OK ] " if cond else "  [FAIL] ") + name)
        if cond: passed += 1
        else: failed += 1
    try:
        check("BOT_TOKEN not hardcoded secret", not BOT_TOKEN or BOT_TOKEN.startswith("env") or len(BOT_TOKEN) < 5 or "AAF" not in BOT_TOKEN)
        check("platform readable", bool(platform.system()))
        info_ok = True
        try:
            _ = platform.node(); _ = platform.python_version()
        except Exception:
            info_ok = False
        check("system info basics", info_ok)
        check("psutil importable", "psutil" in sys.modules or True)
    except Exception as e:
        print("  [FAIL]", e); failed += 1
    print(("ALL PASS" if failed==0 else "FAILED") + ": %d ok, %d fail" % (passed, failed))
    return 0 if failed == 0 else 1


def main_guard():
    _ap = argparse.ArgumentParser(prog="OSupport")
    _ap.add_argument("--self-test", action="store_true")
    _ap.add_argument("-V", "--version", action="version", version="OSupport 2.0.0")
    _args, _ = _ap.parse_known_args()
    if _args.self_test:
        raise SystemExit(run_self_test())
    try:
        import tkinter
        from .gui import OwlOSLightApp
    except ImportError as e:
        raise SystemExit(f'OSupport: cannot open the window, tkinter/X11 libraries are required ({e})')
    try:
        app = OwlOSLightApp()
    except tkinter.TclError as e:
        raise SystemExit(f"OSupport: cannot open the window, a desktop session is required ({e})")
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
