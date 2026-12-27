"""nmcli çıktısını çözümleme."""
import re

def fields(line):
    return [f.replace("\\:", ":").replace("\\\\", "\\") for f in re.split(r"(?<!\\):", line)]

def networks(text):
    """En güçlü sinyalden zayıfa, her ağ bir kez: (bağlı_mı, ad, sinyal, şifreli_mi)"""
    found = {}
    for line in text.splitlines():
        parts = fields(line)
        if len(parts) != 4 or not parts[1] or not parts[2].isdigit():
            continue
        item = (parts[0] == "*", parts[1], int(parts[2]), parts[3] not in ("", "--"))
        old = found.get(item[1])
        if not old or (item[0], item[2]) > (old[0], old[2]):
            found[item[1]] = item
    return sorted(found.values(), key=lambda n: (not n[0], -n[2]))
