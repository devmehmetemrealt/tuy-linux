"""Ses, pil, ekran ve klavye yardımcıları."""
import glob
import json
import os
import re
import subprocess

CONFIG = os.path.expanduser("~/.config/tuy/ayar.json")
SINK = "@DEFAULT_AUDIO_SINK@"

def output(*command):
    try:
        r = subprocess.run(command, capture_output=True, text=True, timeout=3)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return r.stdout if r.returncode == 0 else ""

def parse_volume(text):
    m = re.search(r"Volume:\s*([\d.]+)", text)
    return (round(float(m.group(1)) * 100), "[MUTED]" in text) if m else None

def volume():
    return parse_volume(output("wpctl", "get-volume", SINK))

def set_volume(percent):
    output("wpctl", "set-volume", SINK, f"{max(0, min(100, int(percent)))}%")

def toggle_mute():
    output("wpctl", "set-mute", SINK, "toggle")

def battery(root="/sys/class/power_supply"):
    for path in sorted(glob.glob(f"{root}/BAT*")):
        try:
            with open(f"{path}/capacity") as f, open(f"{path}/status") as s:
                return int(f.read()), s.read().strip() == "Charging"
        except (OSError, ValueError):
            pass
    return None

def parse_xrandr(text):
    """(ekran adı, çözünürlükler, geçerli çözünürlük)"""
    name, modes, current = None, [], None
    for line in text.splitlines():
        if " connected" in line:
            if name:
                break
            name = line.split()[0]
        elif name and (m := re.match(r"\s+(\d+x\d+)\s", line)):
            if m.group(1) not in modes:
                modes.append(m.group(1))
            if "*" in line:
                current = m.group(1)
        elif name and not line.startswith(" "):
            break
    return name, modes, current

def screen():
    return parse_xrandr(output("xrandr", "--query"))

def set_mode(name, mode):
    output("xrandr", "--output", name, "--mode", mode)

def set_keyboard(value):
    layout, _, variant = value.partition(":")
    output("setxkbmap", "-layout", layout, "-variant", variant)

def load():
    try:
        with open(CONFIG, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}

def store(key, value):
    data = load()
    data[key] = value
    os.makedirs(os.path.dirname(CONFIG), exist_ok=True)
    with open(CONFIG, "w", encoding="utf-8") as f:
        json.dump(data, f)

def apply_saved():
    data = load()
    if data.get("klavye"):
        set_keyboard(data["klavye"])
    name, modes, _ = screen()
    if name and data.get("cozunurluk") in modes:
        set_mode(name, data["cozunurluk"])
