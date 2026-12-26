"""Capture one real window by calling the installed FlaUI-MCP server over stdio.

This does not fake or alter anything: it starts the official FlaUI.Mcp.exe MCP
server, asks it for windows_list_windows / windows_focus / windows_screenshot,
and saves the PNG exactly as the server returns it.

Usage:
    python scripts/evidence/flaui_shot.py --title CIT6234_GITBASH --out evidence/selected/S08_task3_raw_problem.png
    python scripts/evidence/flaui_shot.py --list
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image

EXE = Path(os.path.expanduser("~")) / "Tools" / "FlaUI-MCP" / "0.3.2" / "FlaUI.Mcp.exe"


class Mcp:
    def __init__(self):
        self.p = subprocess.Popen(
            [str(EXE)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, text=True, encoding="utf-8", bufsize=1,
        )
        self.n = 0

    def send(self, obj):
        self.p.stdin.write(json.dumps(obj) + "\n")
        self.p.stdin.flush()

    def call(self, method, params=None, timeout=60):
        self.n += 1
        mid = self.n
        self.send({"jsonrpc": "2.0", "id": mid, "method": method, "params": params or {}})
        end = time.time() + timeout
        while time.time() < end:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("MCP server closed stdout")
            try:
                m = json.loads(line)
            except json.JSONDecodeError:
                continue
            if m.get("id") == mid:
                return m
        raise TimeoutError(f"{method} timed out")

    def tool(self, name, args, timeout=60):
        r = self.call("tools/call", {"name": name, "arguments": args}, timeout)
        if "error" in r:
            raise RuntimeError(f"{name}: {r['error']}")
        res = r.get("result", {})
        texts = [c.get("text", "") for c in res.get("content", []) if c.get("type") == "text"]
        return res, "\n".join(texts)

    def close(self):
        try:
            self.p.kill()
        except Exception:
            pass


def crop_terminal_content(src, dst):
    """Crop the blank terminal margins for the report-ready copy.

    The raw screenshot is never changed. Only the title bar and unused black
    space are removed; no text or result row is altered.
    """
    im = Image.open(src).convert("RGB")
    w, h = im.size
    px = im.load()
    # background colour from the bottom-right corner (empty terminal area)
    bg = px[w - 10, h - 10]
    top = 58  # keep everything below the tab/title bar
    minx, miny, maxx, maxy = w, h, 0, 0
    # stay away from the window frame/border at the right and bottom edges
    for y in range(top, h - 40, 2):
        for x in range(0, w - 40, 2):
            r, g, b = px[x, y]
            if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) > 45:
                if x < minx:
                    minx = x
                if x > maxx:
                    maxx = x
                if y < miny:
                    miny = y
                if y > maxy:
                    maxy = y
    if maxx <= minx:
        raise RuntimeError("could not find terminal content to crop")
    left = 0
    right = min(w, maxx + 50)
    upper = max(42, miny - 24)
    lower = min(h - 8, maxy + 28)
    cropped = im.crop((left, upper, right, lower))
    cropped.save(dst)
    # metadata sidecar (not a secret; documents how the copy was made)
    Path(str(dst) + ".source.txt").write_text(
        f"raw={src.name}\nraw_size={w}x{h}\ncrop_box=({left},{upper},{right},{lower})\n", encoding="utf-8"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", help="Windows title text to pick (case-insensitive substring)")
    ap.add_argument("--out", help="Absolute or project-relative output PNG path (report-ready crop)")
    ap.add_argument("--raw", help="Optional path for the unchanged full-window PNG")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--app", default="", help="Optional app name filter for listing")
    a = ap.parse_args()

    m = Mcp()
    try:
        init = m.call("initialize", {
            "protocolVersion": "2024-11-05", "capabilities": {},
            "clientInfo": {"name": "cit6234-evidence-capture", "version": "1.0"},
        })
        m.send({"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}})
        _, listing = m.tool("windows_list_windows", {})
        if a.list:
            print(listing)
            return 0
        if not a.title or not a.out:
            ap.error("--title and --out are required unless --list")
        pick = None
        for line in listing.splitlines():
            mm = re.match(r'- (w\d+): "(.*)" \(([^)]*)\)', line.strip())
            if mm and a.title.lower() in mm.group(2).lower():
                pick = mm.groups()
                break
        if not pick:
            print("No window matches", a.title)
            print(listing)
            return 2
        handle, title, app = pick
        _, fres = m.tool("windows_focus", {"handle": handle})
        time.sleep(0.6)
        out = Path(a.out).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        shot_target = Path(a.raw).resolve() if a.raw else out
        shot_target.parent.mkdir(parents=True, exist_ok=True)
        print(f"window={handle} title={title!r} app={app}")
        print("focus:", fres.strip())
        ok_size = False
        for attempt in range(1, 5):
            _, sres = m.tool("windows_screenshot", {"handle": handle, "savePath": str(shot_target), "overwrite": True}, timeout=90)
            if shot_target.exists():
                with Image.open(shot_target) as im:
                    size = im.size
                if size[0] >= 200 and size[1] >= 100:
                    ok_size = True
                    break
            # window was covered/minimised when captured; bring it back and retry
            m.tool("windows_focus", {"handle": handle})
            time.sleep(1.5)
        print("screenshot:", sres.strip()[:300])
        if not shot_target.exists() or not ok_size:
            print("ERROR: capture failed or window is covered (size", size if shot_target.exists() else None, ")")
            return 4
        with Image.open(shot_target) as im:
            print(f"raw {shot_target} size={im.size} bytes={shot_target.stat().st_size}")
        if a.raw:
            crop_terminal_content(shot_target, out)
            with Image.open(out) as im:
                print(f"cropped {out} size={im.size} bytes={out.stat().st_size}")
        return 0
    finally:
        m.close()


if __name__ == "__main__":
    sys.exit(main())
