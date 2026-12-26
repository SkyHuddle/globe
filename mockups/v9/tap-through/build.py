#!/usr/bin/env python3
"""Builds the tap-through page's data and pictures. Safe to run again at any time.

    python3 build.py

Reads   hot/*.json                (one file per mockup folder; the format is in TAPTHROUGH.md)
Checks  every file, screen, target and tap area, and prints each problem as "<file> | <screen> | <problem>"
Writes  site/img/<id>.webp        (skipped when the picture there is newer than its source)
        site/screens.json         (what site/app.js reads)
Ends with exit code 1 if anything was wrong. Even then it writes the page's data from what is usable,
leaving out only tap areas that lead nowhere, so the page can be looked at while files are still arriving.

Two optional fields beyond TAPTHROUGH.md, both per screen or per tap area:
  "tabs": {"passport": "stick-it-in-05a-day-one"}   other targets for map / places / passport / plus on this screen,
                                                    e.g. while the Passport tab has a dot
  "drag": true                                      on a tap area: dragging it anywhere also follows it
"""
import glob
import json
import os
import re
import sys

from PIL import Image, features

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = "/mnt/project-files/mockups/v9"
HOT = os.path.join(HERE, "hot")
SITE = os.path.join(HERE, "site")
IMG = os.path.join(SITE, "img")

# The menu, in order. An entry is a folder (all its screens, in the order of its file) or one screen's id.
# A screen named by id is taken out of its own folder's group.
GROUPS = [
    ("First launch", ["first-launch"]),
    ("Map", ["map-tab"]),
    ("Add a place and Pull a pin", ["map-tab-03-add", "map-tab-03b-add-stays-open", "pull-a-pin"]),
    ("Places", ["places-tab"]),
    ("Passport", ["passport"]),
    ("Stick it in yourself", ["stick-it-in"]),
    ("A photo behind each sticker", ["sticker-photo"]),
    ("Year wheel", ["year-wheel"]),
    ("Photos", ["photos"]),
    ("Share", ["share"]),
    ("Settings", ["settings"]),
    ("Price (a proposal)", ["price"]),
    ("Large text", ["large-text"]),
    ("Widgets", ["widgets"]),
    ("App Store pictures", ["app-store"]),
]
FOLDERS = [e for _, entries in GROUPS for e in entries if os.path.isdir(os.path.join(SRC, e))]

W, H = 402, 874                      # a phone screen in pt
PHONE_PX = (1206, 2622)              # a phone screen in px
MIN = 44                             # smallest tap area
# Boxes the page adds itself, measured on map-tab/01-home.png (keep in step with site/app.js).
TABBAR = (16, 791, 276, 62)          # x, y, w, h: bar 16..292 by 791..853
PLUS = (324, 791, 62, 62)            # circle, centre (355, 822)
TAB_TARGETS = {"map": "map-tab-01-home", "places": "places-tab-01-list",
               "passport": "passport-01-cover", "plus": "map-tab-03-add"}

PHONE_WIDTH = 804                    # 2x
PICTURE_LONG = 1080
WEBP = features.check("webp")
EXT = ".webp" if WEBP else ".jpg"

problems = []


def bad(where, screen, what):
    problems.append(f"{where} | {screen or '-'} | {what}")


def overlap(a, b):
    return a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]


def read_all():
    """All screens by id, in file order, each with _file (its JSON file) and _folder added."""
    screens = {}
    for path in sorted(glob.glob(os.path.join(HOT, "*.json"))):
        name = os.path.basename(path)
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            folder, listed = data["folder"], data["screens"]
        except (ValueError, KeyError, TypeError) as e:
            bad(name, None, f"cannot be read: {type(e).__name__}: {e}")
            continue
        if name != folder + ".json":
            bad(name, None, f"folder is \"{folder}\", so the file should be {folder}.json")
        if folder not in FOLDERS:
            bad(name, None, f"folder \"{folder}\" is not in the menu (GROUPS in build.py)")
        for s in listed:
            sid, file = s.get("id", ""), s.get("file", "")
            if not re.fullmatch(r"[a-z0-9-]+", sid):
                bad(name, sid, "id may hold only a-z, 0-9 and hyphens")
                continue
            stem = os.path.splitext(os.path.basename(file))[0]
            if sid != f"{folder}-{stem}".lower() or os.path.dirname(file) != folder:
                bad(name, sid, f"id and file do not match the rule \"<folder>-<stem>\" (file: {file})")
            if sid in screens:
                bad(name, sid, f"id is used twice (also in {screens[sid]['_file']})")
                continue
            if not os.path.isfile(os.path.join(SRC, file)):
                bad(name, sid, f"no such picture: {file}")
                continue
            if not s.get("label"):
                bad(name, sid, "no label")
            s["_file"], s["_folder"] = name, folder
            screens[sid] = s
    return screens


def check(s, screens):
    """Checks one screen and returns its tap areas that lead somewhere."""
    name, sid = s["_file"], s["id"]
    with Image.open(os.path.join(SRC, s["file"])) as im:
        s["_px"] = im.size
    kind = s.get("kind", "screen")
    if kind not in ("screen", "picture"):
        bad(name, sid, f"unknown kind \"{kind}\"")
    if kind == "picture":
        if (s.get("w"), s.get("h")) != s["_px"]:
            bad(name, sid, f"w and h are {s.get('w')}x{s.get('h')}, the picture is {s['_px'][0]}x{s['_px'][1]}")
        if s.get("hot") or s.get("tabbar") or s.get("plus"):
            bad(name, sid, "a picture has no tap areas, tab bar or plus")
    elif s["_px"] != PHONE_PX:
        bad(name, sid, f"picture is {s['_px'][0]}x{s['_px'][1]}, not a phone screen; give it \"kind\": \"picture\"")

    if s.get("next") and s["next"] not in screens:
        bad(name, sid, f"next: no screen \"{s['next']}\"")
    for tab, to in s.get("tabs", {}).items():
        if tab not in TAB_TARGETS:
            bad(name, sid, f"tabs: unknown tab \"{tab}\"")
        elif to not in screens:
            bad(name, sid, f"tabs: {tab}: no screen \"{to}\"")

    taken = []
    if s.get("tabbar"):
        taken.append(("the tab bar", TABBAR))
    if s.get("plus"):
        taken.append(("the plus", PLUS))
    good = []
    for a in s.get("hot", []) if kind != "picture" else []:
        label = a.get("label") or "(no label)"
        if not a.get("label"):
            bad(name, sid, f"tap area to {a.get('to')} has no label")
        try:
            box = tuple(float(a[k]) for k in "xywh")
        except (KeyError, TypeError, ValueError):
            bad(name, sid, f"\"{label}\": x, y, w, h must be numbers")
            continue
        if box[2] < MIN or box[3] < MIN:
            bad(name, sid, f"\"{label}\" is {box[2]:g}x{box[3]:g}, smaller than {MIN}x{MIN}")
        if box[0] < 0 or box[1] < 0 or box[0] + box[2] > W or box[1] + box[3] > H:
            bad(name, sid, f"\"{label}\" reaches outside the screen")
        for other, b in taken:
            if overlap(box, b):
                bad(name, sid, f"\"{label}\" overlaps {other}")
        taken.append((f"\"{label}\"", box))
        if a.get("to") not in screens:
            bad(name, sid, f"\"{label}\": no screen \"{a.get('to')}\"")
            continue
        out = {k: a[k] for k in ("x", "y", "w", "h", "to")}
        out["label"] = label
        if a.get("drag"):
            out["drag"] = True
        good.append(out)
    return good


def convert(s):
    """Writes the screen's picture for the page and returns its path relative to site/."""
    src = os.path.join(SRC, s["file"])
    rel = f"img/{s['id']}{EXT}"
    dst = os.path.join(SITE, rel)
    if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(src):
        return rel, False
    w, h = s["_px"]
    scale = PHONE_WIDTH / w if s["_px"] == PHONE_PX else min(1, PICTURE_LONG / max(w, h))
    with Image.open(src) as im:
        im = im.convert("RGB").resize((round(w * scale), round(h * scale)), Image.LANCZOS)
        part = dst + ".part"
        if WEBP:
            im.save(part, "WEBP", quality=84, method=6)
        else:
            im.save(part, "JPEG", quality=86, optimize=True, progressive=True)
    os.replace(part, dst)
    return rel, True


def main():
    os.makedirs(IMG, exist_ok=True)
    screens = read_all()
    placed = {e for _, entries in GROUPS for e in entries if e not in FOLDERS}

    groups, made = [], 0
    for title, entries in GROUPS:
        out = []
        for entry in entries:
            if entry in FOLDERS:
                mine = [s for s in screens.values() if s["_folder"] == entry and s["id"] not in placed]
            else:
                mine = [screens[entry]] if entry in screens else []
            for s in mine:
                hot = check(s, screens)
                image, new = convert(s)
                made += new
                picture = s.get("kind") == "picture"
                item = {
                    "id": s["id"], "label": s.get("label") or s["id"], "image": image,
                    "w": s["_px"][0] if picture else W, "h": s["_px"][1] if picture else H,
                    "kind": "picture" if picture else "screen",
                    "tabbar": bool(s.get("tabbar")) and not picture, "plus": bool(s.get("plus")) and not picture,
                    "hot": hot, "next": s["next"] if s.get("next") in screens else None,
                }
                tabs = {k: v for k, v in s.get("tabs", {}).items() if k in TAB_TARGETS and v in screens}
                if tabs:
                    item["tabs"] = tabs
                out.append(item)
        if out:
            groups.append({"title": title, "screens": out})

    for tab, to in TAB_TARGETS.items():
        if to not in screens:
            bad("(the page)", None, f"{tab}: no screen \"{to}\"")

    part = os.path.join(SITE, "screens.json.part")
    with open(part, "w", encoding="utf-8") as f:
        json.dump({"groups": groups}, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(part, os.path.join(SITE, "screens.json"))
    # The same list as a script, so the page still starts where fetch() is not allowed.
    with open(os.path.join(SITE, "screens.js.part"), "w", encoding="utf-8") as js:
        js.write("window.TAP_SCREENS = " + open(os.path.join(SITE, "screens.json"), encoding="utf-8").read().strip() + ";\n")
    os.replace(os.path.join(SITE, "screens.js.part"), os.path.join(SITE, "screens.js"))

    for p in problems:
        print("PROBLEM", p)
    files = [os.path.join(d, n) for d, _, names in os.walk(SITE) for n in names]
    total = sum(len(g["screens"]) for g in groups)
    wanted = {os.path.basename(s["image"]) for g in groups for s in g["screens"]}
    for n in sorted(set(os.listdir(IMG)) - wanted):
        print("NOTE    not used by any screen: img/" + n)
    missing = [f for f in FOLDERS if not os.path.exists(os.path.join(HOT, f + ".json"))]
    if missing:
        print("NOTE    no file yet for: " + ", ".join(missing))
    print(f"{total} screens in {len(groups)} groups, {made} pictures made, {len(problems)} problems")
    print(f"site/: {len(files)} files, {sum(map(os.path.getsize, files)) / 1e6:.1f} MB")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
