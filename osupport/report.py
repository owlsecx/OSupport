import html
import shutil

import requests

from .constants import BOT_TOKEN, PROJECT_NAME, REPORT_DIR, VERSION
from .deps import datetime, os

LIMIT = 4096        # characters in one Telegram message


def message_parts(name, msg_type, message, profile, now):
    """The report as Telegram messages; a long description goes over several."""
    esc = lambda s: html.escape(str(s), quote=False)
    parts = [f"<b>🦉 {PROJECT_NAME} report</b>\n\n<b>👤 Source:</b> {esc(name[:200])}\n<b>📂 Category:</b> {esc(msg_type)}\n"
             f"<b>📅 Time:</b> {now}\n" + (f"\n<b>🛠 System:</b>\n<code>{esc(profile[:1500])}</code>\n" if profile else "")]
    room = LIMIT - 100
    piece = ""
    for c in message:
        c = esc(c)
        if len(piece) + len(c) > room:
            parts.append(piece)
            piece = ""
        piece += c
    parts.append(piece)
    out = [parts[0]]
    for p in parts[1:]:
        out.append("<b>📝 Description:</b>\n" + p)
    if len(out[0]) + len(out[1]) + 1 <= LIMIT:
        out[:2] = [out[0] + "\n" + out[1]]
    return out


def post(method, **request):
    """Call Telegram; anything but its "ok" is an error."""
    r = requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/{method}", **request)
    try:
        answer = r.json()
    except ValueError:
        answer = {}
    if not (r.ok and isinstance(answer, dict) and answer.get("ok")):
        text = answer.get("description") if isinstance(answer, dict) else ""
        raise ValueError(text or f"HTTP {r.status_code}")


def save_report(name, msg_type, message, profile, now, image):
    """Write the report to a file only the user can read; returns its path."""
    os.makedirs(REPORT_DIR, mode=0o700, exist_ok=True)
    base = os.path.join(REPORT_DIR, "report-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f"))
    text = f"{PROJECT_NAME} {VERSION}\nSource  : {name}\nCategory: {msg_type}\nTime    : {now}\n"
    if image:
        copy = base + os.path.splitext(image)[1].lower()
        shutil.copyfile(image, copy)
        os.chmod(copy, 0o600)
        text += f"Image   : {copy}\n"
    text += f"\nDescription\n{message}\n" + (f"\nSystem\n{profile}\n" if profile else "")
    fd = os.open(base + ".txt", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    return base + ".txt"
