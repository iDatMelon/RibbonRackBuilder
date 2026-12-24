# █╬█ ██ █╬ ███ █╬╬█
# █V█ █▄ █╬ █╬█ ██▄█
# █╬█ █▄ ██ █▄█ █╬██ 

# If you're reading this, I love you. <3
# Even though it was built in reliance with Claude, it still took a long long time to implement and get it working. 
# I have learnt about Tkinter and general python packages in order to create this. 
# As always - Glory to QMC

import ctypes
import difflib
import functools
import json
import os
import random
import re
import struct
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog
from tkinter import font as tkfont
from ctypes import wintypes
import shutil
import stat

import customtkinter as ctk
from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageTk

VERSION = "v11"

CONFIG = {
    "title": "USAR Ribbon Rack Builder",
    "size": "1180x760",
    "minimum_size": (960, 640),
    "ribbon_size": (13, 3),
    "ribbons_per_row": 3,
}

FONT = "Trebuchet MS"
THEMES = {
    "dark": {
        "background": "#000000", "panel": "#111113", "field": "#1A1B1E", "hover": "#25262A",
        "selected": "#1B2A45", "selected_hover": "#223556", "button": "#292A2F",
        "button_hover": "#383A41", "row_button": "#34486E", "active": "#3A3C44",
        "active_hover": "#484B54", "line": "#44464E", "preview": "#1F2023", "knob": "#FFFFFF",
        "text": "#F4F4F5", "muted": "#A4A6AE", "accent": "#2F6FE0", "accent_hover": "#3D7DEE",
        "on_accent": "#FFFFFF", "highlight": "#8DB8FF", "danger": "#FF8370", "good": "#86D0A0",
    },
    "light": {
        "background": "#D5D8DE", "panel": "#FFFFFF", "field": "#F1F2F4", "hover": "#E4E6EA",
        "selected": "#DCE8FD", "selected_hover": "#CCDDFB", "button": "#E2E4E8",
        "button_hover": "#D2D5DB", "row_button": "#BDD2F8", "active": "#C9CDD5",
        "active_hover": "#BCC1CA", "line": "#B4B8C1", "preview": "#DFE2E6", "knob": "#4A4E57",
        "text": "#17181B", "muted": "#535761", "accent": "#2563D4", "accent_hover": "#1D54B8",
        "on_accent": "#FFFFFF", "highlight": "#1D54B8", "danger": "#B3261E", "good": "#1E6B3A",
    },
}
THEME = dict(THEMES["dark"])
DEFAULT_SETTINGS = {"mode": "dark"}
PREVIEW_ZOOM = 6

UNIFORM_RANKS = {
    "E1": ("PV1", "Private"), "E2": ("PV2", "Private"), "E3": ("PFC", "Private First Class"),
    "E4A": ("SPC", "Specialist"), "E4B": ("CPL", "Corporal"), "E5": ("SGT", "Sergeant"),
    "E6": ("SSG", "Staff Sergeant"), "E7": ("SFC", "Sergeant First Class"),
    "E8A": ("MSG", "Master Sergeant"), "E8B": ("1SG", "First Sergeant"),
    "E9A": ("SGM", "Sergeant Major"), "E9B": ("CSM", "Command Sergeant Major"),
    "E9C": ("SMA", "Sergeant Major of the Army"),
    "O1": ("2LT", "Second Lieutenant"), "O2": ("1LT", "First Lieutenant"),
    "O3": ("CPT", "Captain"), "O4": ("MAJ", "Major"), "O5": ("LTC", "Lieutenant Colonel"),
    "O6": ("COL", "Colonel"), "O7": ("BG", "Brigadier General"), "O8": ("MG", "Major General"),
    "O9": ("LTG", "Lieutenant General"), "O10": ("GEN", "General"),
}
GENERAL_RANKS = ("O7", "O8", "O9", "O10")
UNIFORM_CHEST = (231, 56, 359, 186)
UNIFORM_NAMETAPE = (246, 118, 277, 127)
UNIFORM_RACK = (310, 113)
UNIFORM_SLEEVE = (160, 300, 290, 440)
UNIFORM_MAX_ROWS = 13
NAMETAPE_PLATE = os.path.join("Templates", "AGSU", "AGSUNametape.png")
NAMETAPE_COLOR = "#DCCBBF"
NAMETAPE_ZOOM = 10
NAMETAPE_FONT = {
    " ": "0 0 0 0 0",
    "A": "010 101 111 101 101", "B": "110 101 110 101 110", "C": "11 10 10 10 11",
    "D": "110 101 101 101 110", "E": "11 10 11 10 11", "F": "11 10 11 10 10",
    "G": "111 100 100 101 111", "H": "101 101 111 101 101", "I": "111 010 010 010 111",
    "J": "0111 0010 0010 1010 0110", "K": "101 101 110 101 101", "L": "10 10 10 10 11",
    "M": "11011 10101 10101 10001 10001", "N": "1001 1101 1111 1011 1001",
    "O": "111 101 101 101 111", "P": "111 101 111 100 100", "Q": "1110 1010 1010 1010 1111",
    "R": "111 101 110 101 101", "S": "11 10 11 01 11", "T": "111 010 010 010 010",
    "U": "101 101 101 101 111", "V": "101 101 101 101 010",
    "W": "10001 10001 10001 10101 11111", "X": "101 101 010 101 101",
    "Y": "101 101 010 010 010", "Z": "111 001 010 100 111",
    "0": "111 101 101 101 111", "1": "010 110 010 010 111", "2": "110 001 010 100 111",
    "3": "110 001 010 001 110", "4": "101 101 111 001 001", "5": "111 100 111 001 111",
    "6": "111 100 111 101 111", "7": "111 101 001 001 001", "8": "111 101 010 101 111",
    "9": "111 101 111 001 001",
}
NAMETAPE_FONT = {char: rows.split() for char, rows in NAMETAPE_FONT.items()}

RIBBON_TABLE = [
    ("Medal of Honor", "moh.png", None , None),
    ("Army Distinguished Service Cross", "adsc.png", ("Leaves", 9), None),
    ("Defense Distinguished Service", "dds.png", ("Leaves", 9), None),
    ("Army Distinguished Service", "ads.png", ("Leaves", 9), None),
    ("Silver Star", "silverstar.png", ("Leaves", 9), None),
    ("Defense Superior Service", "defensesuperiorservice.png", ("Leaves", 9), None),
    ("Legion of Merit", "lom.png", ("Leaves", 9), None),
    ("Distinguished Flying Cross", "distinguishedflyingcross.png", ("Leaves", 9), None),
    ("Soldier Medal", "soldiermedal.png", ("Leaves", 9), None),
    ("Bronze Star", "bronzestar.png", ("Leaves", 9), None),
    ("Purple Heart", "purpleheart.png", None, None),
    ("Defense Meritorious Service", "dms.png", ("Leaves", 9), None),
    ("Meritorious Service", "ms.png", ("Leaves", 9), None),
    ("Air Medal", "airmedal.png", ("Leaves", 9), None),
    ("Joint Service Commendation", "jointservicecommendation.png", ("Leaves", 9), None),
    ("Army Commendation", "commendation.png", ("Leaves", 9), None),
    ("Joint Service Achievement", "jsa.png", ("Leaves", 9), None),
    ("Army Achievement", "achievement.png", ("Leaves", 9), None),
    ("Public Service Commendation Medal", "publicservice.png", ("Leaves", 9), None),
    ("War Games", "wargames.png", ("Leaves", 9), None),
    ("Army Good Conduct", "goodconduct.png", ("AGC", 6), None),
    ("Army Occupation Ribbon", "occupation.png", ("Leaves", 9), None),
    ("Military Justice Ribbon", "mjr.png", None, None),
    ("National Defense Service", "nds.png", None, None),
    ("Antarctica Service", "antartica.png", ("OtherStars", 4), None),
    ("Armed Forces Expeditionary Medal", "armedforcesexpeditionary.png", None, None),
    ("South West Asia Service", "swasia.png", ("Deployment", 3), None),
    ("Kosovo Campaign", "kosovo.png", ("Deployment", 3), None),
    ("Afghanistan Campaign", "afghanistan.png", ("Deployment", 3), None),
    ("Iraq Campaign", "iraq.png", ("Deployment", 3), None),
    ("Joint Special Operations Campaign", "jsoc.png", ("Deployment", 3), None),
    ("GWT Expeditionary", "gwtexpeditionary.png", None, None),
    ("GWT Service", "gwtservice.png", None, None),
    ("Armed Forces Service Ribbon", "forcesservice.png", ("OtherStars", 4), None),
    ("Humanitarian Service Ribbon", "humanitarian.png", ("OtherStars", 4), None),
    ("Outstanding Volunteer", "outstandingvolunteer.png", ("Leaves", 9), None),
    ("Army Recruiting Ribbon", "recruiting.png", None, None),
    ("Army Sea Duty", "seaduty.png", ("Deployment", 3), None),
    ("NCO Professional Development", "NCOribbon.png", None, None),
    ("Army Service", "armyservice.png", None, None),
    ("Oversea Service", "overseas.png", None, None),
    ("Combat Readiness", "combatreadiness.png", None, None),
    ("Order of the British Empire", "britishempire.png", None, None),
    ("Queens Dedication Medal", "queensdedication.png", None, None),
    ("Turkish Marksmanship", "turkish.png", ("TM", 4), None),
    ("UN Ribbon", "UN.png", None, None),
    ("NATO MS", "NATOms.png", None, None),
    ("NATO Non Article 5", "non_ar-5.png", (os.path.join("NATO", "NonAR-5"), 3), None),
    ("NATO Article 5", "ar-5.png", (os.path.join("NATO", "AR-5"), 3), None),
    ("Kuwait Liberation Ribbon", "kuwait.png", None, None),
    ("Korean War Service", "koreanwar.png", None, None),
    ("Legion of Merit Officer", "lom_officer.png", None, "Legion of Merit"),
    ("Legion of Merit Commander", "lom_commander.png", None, "Legion of Merit"),
]

RIBBON_NAMES = [name for name, _, _, variant_of in RIBBON_TABLE if variant_of is None]
ORDER_OF_PRECEDENCE = {name: i + 1 for i, name in enumerate(RIBBON_NAMES)}
RIBBON_FILES = {name: filename for name, filename, _, _ in RIBBON_TABLE}
LOM_VARIANTS = {
    name for name, _, _, variant_of in RIBBON_TABLE
    if variant_of == "Legion of Merit"
}
LOM_LABELS = [
    ("Basic", "Legion of Merit"),
    ("Officer", "Legion of Merit Officer"),
    ("Commander", "Legion of Merit Commander"),
]
DEVICE_CONFIG = {
    name: device for name, _, device, variant_of in RIBBON_TABLE
    if device is not None and variant_of is None
}

PRESETS = {
    "E2+ Ribbons": ["National Defense Service", "GWT Service", "Army Service"],
    "Deployment Ribbons": ["GWT Expeditionary", "Oversea Service", "Armed Forces Expeditionary Medal"],
    "NCO Ribbon": ["NCO Professional Development"],
}

CUSTOM_DEVICE_TYPES = {
    "None": (None, 1),
    "Leaves": ("Leaves", 9),
    "Deployment": ("Deployment", 3),
    "AGC Oak Leaf": ("AGC", 6),
    "Other Stars": ("OtherStars", 4),
    "Turkish Marksmanship": ("TM", 4),
    "NATO Article 5": (os.path.join("NATO", "AR-5"), 3),
    "NATO Non Article 5": (os.path.join("NATO", "NonAR-5"), 3),
}

RIBBON_KEYWORDS = [
    ("NATO Non Article 5", ["nato non", "non article", "non ar"]),
    ("NATO Article 5", ["isaf", "nato article", "article 5", "nato ar", "ar 5"]),
    ("NATO MS", ["nato meritorious", "nato ms", "nato msm"]),
    ("UN Ribbon", ["un", "united nations"]),
    ("Turkish Marksmanship", ["turkish", "turkey"]),
    ("Queens Dedication Medal", ["queens", "queen", "dedication"]),
    ("Order of the British Empire", ["british", "obe"]),
    ("Kuwait Liberation Ribbon", ["kuwait", "klm"]),
    ("Korean War Service", ["korean", "korea war", "kwsm"]),
    ("Medal of Honor", ["medal honor", "medal honour", "moh"]),
    ("Legion of Merit Commander", ["legion merit commander", "lom commander"]),
    ("Legion of Merit Officer", ["legion merit officer", "lom officer"]),
    ("Legion of Merit", ["legion merit", "lom"]),
    ("Distinguished Flying Cross", ["distinguished flying", "flying cross", "dfc"]),
    ("Army Distinguished Service Cross", ["distinguished cross", "dsc"]),
    ("Public Service Commendation Medal", ["public service", "public commendation"]),
    ("Defense Distinguished Service", ["defense distinguished", "ddsm"]),
    ("Army Distinguished Service", ["distinguished service", "adsm"]),
    ("Defense Superior Service", ["superior", "dssm"]),
    ("Defense Meritorious Service", ["defense meritorious", "dmsm"]),
    ("Meritorious Service", ["meritorious", "msm"]),
    ("Silver Star", ["silver star"]),
    ("Bronze Star", ["bronze star", "bsm"]),
    ("Soldier Medal", ["soldier medal", "soldiers medal"]),
    ("Purple Heart", ["purple"]),
    ("Air Medal", ["air medal"]),
    ("Joint Service Commendation", ["joint commendation", "jscm"]),
    ("Joint Service Achievement", ["joint achievement", "jsam"]),
    ("Army Commendation", ["commendation", "arcom"]),
    ("Army Achievement", ["achievement", "aam"]),
    ("War Games", ["wargames", "wargame", "war games"]),
    ("Army Good Conduct", ["good conduct", "agcm"]),
    ("Army Occupation Ribbon", ["occupation"]),
    ("Military Justice Ribbon", ["justice"]),
    ("National Defense Service", ["national defense", "ndsm"]),
    ("Antarctica Service", ["antarctica", "antarctic"]),
    ("South West Asia Service", ["southwest", "south west", "swasm"]),
    ("Kosovo Campaign", ["kosovo"]),
    ("Afghanistan Campaign", ["afghanistan", "afghan"]),
    ("Iraq Campaign", ["iraq"]),
    ("Joint Special Operations Campaign", ["special operations", "jsoc"]),
    ("GWT Expeditionary", [
        "gwt expeditionary", "gwot expeditionary", "terrorism expeditionary", "gwotem"
    ]),
    ("GWT Service", ["gwt service", "gwot service", "terrorism service", "gwotsm"]),
    ("Armed Forces Expeditionary Medal", ["armed expeditionary", "afem"]),
    ("Humanitarian Service Ribbon", ["humanitarian"]),
    ("Armed Forces Service Ribbon", ["armed forces service", "afsm"]),
    ("Outstanding Volunteer", ["volunteer", "movsm"]),
    ("Army Recruiting Ribbon", ["recruiting", "recruiter"]),
    ("Army Sea Duty", ["sea duty"]),
    ("NCO Professional Development", ["nco", "noncommissioned", "professional development"]),
    ("Oversea Service", ["overseas", "oversea"]),
    ("Combat Readiness", ["readiness"]),
    ("Army Service", ["army service"]),
]
RIBBON_ACRONYMS = {
    "adsc": "Army Distinguished Service Cross",
    "dds": "Defense Distinguished Service",
    "ads": "Army Distinguished Service",
    "ss": "Silver Star",
    "dss": "Defense Superior Service",
    "sm": "Soldier Medal",
    "bs": "Bronze Star",
    "dms": "Defense Meritorious Service",
    "am": "Air Medal",
    "jsc": "Joint Service Commendation",
    "ac": "Army Commendation",
    "acm": "Army Commendation",
    "jsa": "Joint Service Achievement",
    "psc": "Public Service Commendation Medal",
    "wg": "War Games",
    "agc": "Army Good Conduct",
    "ao": "Army Occupation Ribbon",
    "mj": "Military Justice Ribbon",
    "asm": "Antarctica Service",
    "afe": "Armed Forces Expeditionary Medal",
    "swas": "South West Asia Service",
    "kos": "Kosovo Campaign",
    "afc": "Afghanistan Campaign",
    "icm": "Iraq Campaign",
    "jso": "Joint Special Operations Campaign",
    "gwote": "GWT Expeditionary",
    "gwots": "GWT Service",
    "afs": "Armed Forces Service Ribbon",
    "ov": "Outstanding Volunteer",
    "ar": "Army Recruiting Ribbon",
    "asd": "Army Sea Duty",
    "ncopd": "NCO Professional Development",
    "asr": "Army Service",
    "osr": "Oversea Service",
    "cr": "Combat Readiness",
    "qd": "Queens Dedication Medal",
}
KEYWORD_SETS = [
    (name, [frozenset(phrase.split()) for phrase in phrases])
    for name, phrases in RIBBON_KEYWORDS
]
KEYWORD_VOCABULARY = sorted({
    word for _, phrases in KEYWORD_SETS for phrase in phrases for word in phrase
    if len(word) >= 6
})
UNSUPPORTED_AWARD = re.compile(r"\b(navy|naval|marines?|coast guard|air force|unit|staff)\b")
RIBBON_COUNT = re.compile(
    r"\bx\s*(\d+)\b|\b(\d+)x\b|^\s*(\d+)\s+x\b(?!\s*\d)|\(\s*(\d{1,2})\s*\)"
)
COUNT_TEXT = re.compile(
    r"^\s*\d+\s+x\b(?!\s*\d)|[\s\-\u2013\u2014]*"
    r"(?:\(\s*\d{1,2}\s*\)|\(?\s*(?:\bx\s*\d+\b|\b\d+x\b)\s*\)?)",
    re.IGNORECASE
)
FILLER_WORDS = {"the", "of", "and", "medal", "ribbon"}


@functools.lru_cache(maxsize=2048)
def RibbonWords(text):
    text = re.sub("['\u2019`]", "", text.lower())
    return tuple(re.findall(r"[^\W\d_]+|\d+", text))


def MatchRibbonName(text, custom_names=()):
    words = RibbonWords(text)
    present = set(words)
    for name in (*RIBBON_FILES, *custom_names):
        if words and RibbonWords(name) == words:
            return name
    significant = present - FILLER_WORDS
    if not significant:
        return None

    for name in RIBBON_FILES:
        if set(RibbonWords(name)) - FILLER_WORDS == significant:
            return name
    vague_match = None
    for name in sorted(custom_names, key=len, reverse=True):
        custom_words = set(RibbonWords(name))
        custom_significant = custom_words - FILLER_WORDS
        if not custom_significant or not custom_words <= present:
            continue
        if len(custom_significant) > 1 or custom_significant == significant:
            return name
        vague_match = vague_match or name
    return MatchBuiltInRibbon(words) or vague_match


def MatchBuiltInRibbon(words):
    present = set(words)
    if UNSUPPORTED_AWARD.search(" ".join(words)):
        return None

    for word in words:
        if len(word) >= 6 and word not in KEYWORD_VOCABULARY:
            present.update(difflib.get_close_matches(word, KEYWORD_VOCABULARY, n=1, cutoff=0.84))
    for name, phrases in KEYWORD_SETS:
        if any(phrase <= present for phrase in phrases):
            return name
    for previous, word in zip(("", *words), words):
        if word in RIBBON_ACRONYMS and (previous, word) != ("i", "am"):
            return RIBBON_ACRONYMS[word]
    return None


def ParseRibbonEntry(text, custom_names=()):
    """Return (ribbon name or None, count), or None if there is nothing to read.

    Only the ribbon keywords and an optional "x2" matter; anything else in the
    entry, such as a "C" or "V" device, is ignored.
    """
    cleaned = text.lower().replace("\u00d7", "x")
    count_match = RIBBON_COUNT.search(cleaned)
    count = int(next(filter(None, count_match.groups()))) if count_match else 1
    cleaned = RIBBON_COUNT.sub(" ", cleaned)
    cleaned = re.sub('["\u201c\u201d][^"\u201c\u201d]{0,3}["\u201c\u201d]', " ", cleaned)
    if not any(len(word) > 1 for word in RibbonWords(cleaned)):
        return None
    return MatchRibbonName(cleaned, custom_names), count


def ParseRibbonList(text, custom_names=()):
    """Return ({ribbon name: count}, [unrecognized entries])."""
    matches = {}
    unknown = []
    for entry in re.split(r"[\n,;]+", text):
        parsed = ParseRibbonEntry(entry, custom_names)
        if parsed is None:
            continue
        name, count = parsed
        if name is None:
            unknown.append(entry.strip())
        else:
            matches[name] = max(count, matches.get(name, 1))
    return matches, unknown


def WithCount(entry, count):
    """Set the "x2" on a list entry, leaving the rest of its wording alone."""
    indent = entry[:len(entry) - len(entry.lstrip())]
    body = COUNT_TEXT.sub(" ", entry.replace("\u00d7", "x")).strip()
    return f"{indent}{body} - x{count}" if count > 1 else indent + body


def UpdateRibbonListText(text, wanted, rank, custom_names=()):
    """Edit the list so it names exactly the ribbons in wanted ({name: count}).

    Existing wording, order and unrecognized entries are kept. New ribbons go
    in by precedence, using rank(name).
    """
    pieces = re.split(r"([\n,;]+)", text) + [""]
    old = [(pieces[i], pieces[i + 1]) for i in range(0, len(pieces), 2)]
    current, _ = ParseRibbonList(text, custom_names)
    entries = []
    seen = set()
    starts_line = False
    for entry, separator in old:
        parsed = ParseRibbonEntry(entry, custom_names)
        name = parsed[0] if parsed else None
        changed = name is not None and wanted.get(name) != current[name]
        if name is not None and (name not in wanted or (changed and name in seen)):
            if entries and "\n" not in entries[-1][1]:
                entries[-1][1] = separator
            else:
                starts_line = "\n" not in separator
            continue
        if starts_line:
            entry = entry.lstrip()
            starts_line = False
        if changed:
            entry = WithCount(entry, wanted[name])
        seen.add(name)
        entries.append([entry, separator, name])

    while entries and not entries[-1][0].strip():
        entries.pop()
    for name in sorted((name for name in wanted if name not in seen), key=rank):
        line = WithCount(name, wanted[name])
        if ParseRibbonList(line, custom_names)[0] != {name: wanted[name]}:
            continue
        index = next(
            (i for i, item in enumerate(entries) if item[2] and rank(item[2]) > rank(name)),
            len(entries),
        )
        separator = "\n"
        if index == len(entries):
            if entries and "\n" not in entries[-1][1]:
                entries[-1][1] = "\n"
        elif index and "\n" not in entries[index - 1][1]:
            separator = entries[index - 1][1]
            line = " " + line
        entries.insert(index, [line, separator, name])
    return "".join(entry + separator for entry, separator, _ in entries)


def ResourcePath(relative_path):
    base = getattr(sys, "_MEIPASS", None)
    if base:
        return os.path.join(base, relative_path)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), relative_path)


if getattr(sys, "frozen", False):
    try:
        os.chdir(os.path.dirname(sys.executable))
    except OSError:
        pass


def LoadRgba(path, size=None):
    with Image.open(path) as source:
        image = source.convert("RGBA")
    if size:
        image = image.resize(size, Image.Resampling.NEAREST)
    return image


def BuildNametape(text):
    """Draw text centered on the nametape plate. Raises ValueError if it cannot be drawn."""
    text = " ".join(text.upper().split())
    if set(text) - set(NAMETAPE_FONT):
        raise ValueError("Letters and numbers only.")
    plate = LoadRgba(ResourcePath(NAMETAPE_PLATE))
    space = plate.width - 2
    width = sum(len(NAMETAPE_FONT[char][0]) + 1 for char in text) - 1 if text else 0
    if width > space:
        raise ValueError("Name too long.")
    color = ImageColor.getcolor(NAMETAPE_COLOR, "RGBA")
    left = 1 + (space - width) // 2
    top = (plate.height - 5) // 2
    for char in text:
        glyph = NAMETAPE_FONT[char]
        for y, row in enumerate(glyph):
            for x, pixel in enumerate(row):
                if pixel == "1":
                    plate.putpixel((left + x, top + y), color)
        left += len(glyph[0]) + 1
    return plate


def UniformTemplate(gender, rank):
    category = "Officer" if rank.startswith("O") else "Enlisted"
    filename = f"{rank}_AGSU_{gender}.png"
    return LoadRgba(ResourcePath(os.path.join("Templates", "AGSU", gender, category, filename)))


def RankInsignia(rank):
    bare = UniformTemplate("Male", "E1").crop(UNIFORM_SLEEVE).convert("RGB")
    sleeve = UniformTemplate("Male", rank).crop(UNIFORM_SLEEVE).convert("RGB")
    changed = ImageChops.difference(sleeve, bare).convert("L").point(lambda v: 255 if v > 40 else 0)
    box = changed.getbbox()
    if box is None:
        return None
    return sleeve.crop((box[0] - 2, box[1] - 2, box[2] + 2, box[3] + 2))


def SafeFilename(value, fallback):
    cleaned = "".join(char for char in value.strip() if char.isalnum() or char in "_-").lower()
    return cleaned or fallback


def BaseRibbonName(name):
    return "Legion of Merit" if name in LOM_VARIANTS else name


def CustomRibbonDataDir():
    if getattr(sys, "frozen", False):
        base = os.path.dirname(sys.executable)
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, "CustomRibbons")


def SettingsPath():
    return os.path.join(os.path.dirname(CustomRibbonDataDir()), "settings.json")


def LoadSettings():
    try:
        with open(SettingsPath(), "r", encoding="utf-8") as file:
            saved = json.load(file)
    except (OSError, ValueError):
        saved = None
    if isinstance(saved, dict) and saved.get("mode") in ("dark", "light"):
        return {"mode": saved["mode"]}
    return dict(DEFAULT_SETTINGS)


def SaveSettings(settings):
    path = SettingsPath()
    with open(path + ".tmp", "w", encoding="utf-8") as file:
        json.dump(settings, file, indent=2)
    os.replace(path + ".tmp", path)


def DefaultSaveFolder():
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    return downloads if os.path.isdir(downloads) else os.getcwd()


class RibbonListView:
    """The ribbon checklist, drawn on one canvas.

    Hundreds of real widgets made startup and resizing slow; this redraws in a
    few milliseconds however many ribbons there are.
    """

    ROW_HEIGHT = 38

    def __init__(self, parent, app):
        self.app = app
        self.frame = ctk.CTkFrame(parent, fg_color=THEME["field"], corner_radius=4)
        self.frame.grid_rowconfigure(0, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)
        self.canvas = tk.Canvas(
            self.frame, bg=THEME["field"], highlightthickness=0, bd=0, takefocus=1
        )
        self.canvas.grid(row=0, column=0, sticky="nsew", padx=(4, 0), pady=4)
        self.scrollbar = ctk.CTkScrollbar(
            self.frame, command=self.canvas.yview, fg_color="transparent",
            button_color=THEME["line"], button_hover_color=THEME["muted"]
        )
        self.scrollbar.grid(row=0, column=1, sticky="ns", padx=2, pady=4)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.query = ""
        self.names = []
        self.zones = []
        self.hover_row = None
        self.focus_name = None
        self.confirm_delete = None
        self.confirm_after_id = None
        self.drag_name = None
        self.drag_gap = None
        self.redraw_after_id = None
        self.images = {}
        self.scale = None

        bind = self.canvas.bind
        bind("<Configure>", lambda _event: self.ScheduleRedraw(40))
        bind("<Motion>", self.OnMotion)
        bind("<Leave>", lambda _event: self.SetHover(None))
        bind("<ButtonPress-1>", self.OnPress)
        bind("<B1-Motion>", self.OnDrag)
        bind("<ButtonRelease-1>", self.OnRelease)
        bind("<MouseWheel>", self.OnWheel)
        bind("<Up>", lambda _event: self.MoveFocus(-1))
        bind("<Down>", lambda _event: self.MoveFocus(1))
        bind("<Alt-Up>", lambda _event: self.MoveFocusedCustom(-1))
        bind("<Alt-Down>", lambda _event: self.MoveFocusedCustom(1))
        bind("<space>", lambda _event: self.WithFocused(self.app.ToggleRibbon))
        bind("<Return>", lambda _event: self.WithFocused(self.app.ToggleRibbon))
        for key in ("<Right>", "<plus>", "<equal>", "<KP_Add>"):
            bind(key, lambda _event: self.WithFocused(lambda n: self.app.StepDevice(n, 1)))
        for key in ("<Left>", "<minus>", "<KP_Subtract>"):
            bind(key, lambda _event: self.WithFocused(lambda n: self.app.StepDevice(n, -1)))
        bind("<FocusIn>", lambda _event: self.ScheduleRedraw())
        bind("<FocusOut>", lambda _event: self.ScheduleRedraw())

    def ScheduleRedraw(self, delay=1):
        if self.redraw_after_id is not None:
            self.canvas.after_cancel(self.redraw_after_id)
        self.redraw_after_id = self.canvas.after(delay, self.Redraw)

    def PrepareScale(self):
        scale = self.frame._get_widget_scaling()
        if scale == self.scale:
            return
        self.scale = scale
        self.images.clear()
        self.font = tkfont.Font(family=FONT, size=-round(14 * scale))
        self.small_font = tkfont.Font(family=FONT, size=-round(12 * scale))
        self.step_font = tkfont.Font(family=FONT, size=-round(17 * scale), weight="bold")
        self.row_height = round(self.ROW_HEIGHT * scale)
        self.canvas.configure(yscrollincrement=max(1, self.row_height // 2))

    def CheckImage(self, checked):
        key = ("check", checked)
        if key not in self.images:
            size = round(18 * self.scale)
            big = size * 4
            image = Image.new("RGBA", (big, big), (0, 0, 0, 0))
            draw = ImageDraw.Draw(image)
            draw.rounded_rectangle(
                (2, 2, big - 3, big - 3), radius=big // 8,
                fill=THEME["accent"] if checked else THEME["field"],
                outline=THEME["accent"] if checked else THEME["muted"], width=max(4, big // 14)
            )
            if checked:
                points = [(big * .24, big * .52), (big * .43, big * .71), (big * .77, big * .30)]
                draw.line(points, fill=THEME["on_accent"], width=big // 8, joint="curve")
            image = image.resize((size, size), Image.Resampling.LANCZOS)
            self.images[key] = ImageTk.PhotoImage(image)
        return self.images[key]

    def RibbonPhoto(self, name):
        count = self.app.DeviceCount(name)
        key = (name, count)
        if key not in self.images:
            zoom = max(2, round(4 * self.scale))
            image = self.app.WithDevice(self.app.RibbonImage(name), name)
            width, height = CONFIG["ribbon_size"]
            image = image.resize((width * zoom, height * zoom), Image.Resampling.NEAREST)
            self.images[key] = ImageTk.PhotoImage(image)
        return self.images[key]

    def CancelTimers(self):
        for after_id in (self.redraw_after_id, self.confirm_after_id):
            if after_id is not None:
                self.canvas.after_cancel(after_id)
        self.redraw_after_id = self.confirm_after_id = None

    def ForgetImages(self):
        self.images.clear()

    def Redraw(self):
        if self.redraw_after_id is not None:
            self.canvas.after_cancel(self.redraw_after_id)
            self.redraw_after_id = None
        self.PrepareScale()
        self.names = self.app.FilterRibbons(self.query)
        self.zones = []
        canvas = self.canvas
        canvas.delete("all")
        width = canvas.winfo_width()
        height = canvas.winfo_height()
        for index, name in enumerate(self.names):
            self.DrawRow(index, name, width)
        if not self.names:
            canvas.create_text(
                width // 2, round(48 * self.scale), fill=THEME["muted"], font=self.font,
                text=f"No ribbon matches \u201c{self.query.strip()}\u201d", width=width * 0.8
            )
        total = len(self.names) * self.row_height
        canvas.configure(scrollregion=(0, 0, width, max(total, height)))

    def RowColor(self, index):
        name = self.names[index]
        if self.app.ribbon_vars[name].get():
            return THEME["selected_hover"] if index == self.hover_row else THEME["selected"]
        return THEME["hover"] if index == self.hover_row else THEME["field"]

    def DrawRow(self, index, name, width):
        s = self.scale
        canvas = self.canvas
        top = index * self.row_height
        middle = top + self.row_height // 2
        selected = self.app.ribbon_vars[name].get()
        custom = name in self.app.custom_ribbons
        focused = name == self.focus_name and canvas.focus_get() is canvas
        zones = []

        canvas.create_rectangle(
            0, top, width - 1, top + self.row_height - 2, tags=f"bg{index}",
            fill=self.RowColor(index), outline=THEME["highlight"] if focused else ""
        )
        if selected:
            canvas.create_rectangle(
                0, top, round(3 * s), top + self.row_height - 1, fill=THEME["accent"], outline=""
            )
        canvas.create_image(round(14 * s), middle, anchor="w", image=self.CheckImage(selected))
        shown = self.app.lom_variant.get() if name == "Legion of Merit" else name
        canvas.create_image(round(44 * s), middle, anchor="w", image=self.RibbonPhoto(shown))

        right = width - round(10 * s)

        def Button(text, action, color=THEME["text"], minimum=28, fill=THEME["row_button"], font=None):
            nonlocal right
            font = font or self.small_font
            size = max(round(minimum * s), font.measure(text) + round(14 * s))
            half = round(12 * s)
            canvas.create_rectangle(
                right - size, middle - half, right, middle + half, fill=fill, outline=""
            )
            canvas.create_text(
                right - size // 2, middle, text=text, fill=color, font=font
            )
            zones.append((right - size, right, action))
            right -= size + round(3 * s)

        if custom:
            if self.confirm_delete == name:
                Button("Delete?", "delete", "#17190F", fill=THEME["danger"])
            else:
                Button("\u2715", "ask_delete", THEME["danger"])
            if not self.query.strip():
                Button("\u2195 Drag", "drag", THEME["muted"])
            right -= round(6 * s)
        if selected and self.app.MaxDeviceCount(name) > 1:
            count = self.app.DeviceCount(name)
            maximum = self.app.MaxDeviceCount(name)
            Button("+", "more", THEME["text"] if count < maximum else THEME["muted"], font=self.step_font)
            size = round(30 * s)
            canvas.create_text(
                right - size // 2, middle, text=f"x{count}", font=self.font,
                fill=THEME["highlight"] if count > 1 else THEME["text"]
            )
            zones.append((right - size, right, None))
            right -= size + round(3 * s)
            Button("\u2212", "less", THEME["text"] if count > 1 else THEME["muted"], font=self.step_font)
            right -= round(6 * s)
        if selected and name == "Legion of Merit":
            for label, variant in reversed(LOM_LABELS):
                active = self.app.lom_variant.get() == variant
                Button(
                    label, ("variant", variant),
                    THEME["on_accent"] if active else THEME["text"],
                    fill=THEME["accent"] if active else THEME["button"]
                )

        left = round(106 * s)
        label = name
        if self.font.measure(label) > right - left:
            while label and self.font.measure(label + "\u2026") > right - left:
                label = label[:-1]
            label = label.rstrip() + "\u2026"
        canvas.create_text(
            left, middle, anchor="w", text=label, font=self.font, fill=THEME["text"]
        )
        self.zones.append(zones)

    def RowAt(self, event):
        index = int(self.canvas.canvasy(event.y) // self.row_height) if self.names else -1
        return index if 0 <= index < len(self.names) else None

    def ActionAt(self, index, x):
        for left, right, action in self.zones[index]:
            if left <= x <= right:
                return action
        return "toggle"

    def SetHover(self, index):
        if index == self.hover_row:
            return
        previous, self.hover_row = self.hover_row, index
        for row in (previous, index):
            if row is not None and row < len(self.names):
                self.canvas.itemconfigure(f"bg{row}", fill=self.RowColor(row))

    def OnMotion(self, event):
        index = self.RowAt(event)
        self.SetHover(index)
        action = self.ActionAt(index, event.x) if index is not None else None
        cursor = "" if action is None else "sb_v_double_arrow" if action == "drag" else "hand2"
        if self.canvas.cget("cursor") != cursor:
            self.canvas.configure(cursor=cursor)

    def OnPress(self, event):
        self.canvas.focus_set()
        index = self.RowAt(event)
        if index is None:
            return
        name = self.names[index]
        action = self.ActionAt(index, event.x)
        self.focus_name = name
        if action != "delete":
            self.CancelDelete()
        if action == "toggle":
            self.app.ToggleRibbon(name)
        elif action in ("more", "less"):
            self.app.StepDevice(name, 1 if action == "more" else -1)
        elif action == "ask_delete":
            self.confirm_delete = name
            self.confirm_after_id = self.canvas.after(4000, self.CancelDelete)
            self.Redraw()
        elif action == "delete":
            self.CancelDelete()
            self.app.DeleteCustomRibbon(name)
        elif action == "drag":
            self.drag_name = name
            self.drag_gap = None
        elif isinstance(action, tuple):
            self.app.lom_variant.set(action[1])
            self.app.RedrawPreview()

    def CancelDelete(self):
        if self.confirm_after_id is not None:
            self.canvas.after_cancel(self.confirm_after_id)
            self.confirm_after_id = None
        if self.confirm_delete is not None:
            self.confirm_delete = None
            self.Redraw()

    def OnDrag(self, event):
        if self.drag_name is None:
            return
        if event.y < self.row_height:
            self.Scroll(-1)
        elif event.y > self.canvas.winfo_height() - self.row_height:
            self.Scroll(1)
        gap = round(self.canvas.canvasy(event.y) / self.row_height)
        self.drag_gap = max(0, min(gap, len(self.names)))
        y = max(1, self.drag_gap * self.row_height - 1)
        self.canvas.delete("drop")
        self.canvas.create_line(
            0, y, self.canvas.winfo_width(), y, tags="drop",
            fill=THEME["highlight"], width=max(2, round(3 * self.scale))
        )

    def OnRelease(self, _event):
        name, gap = self.drag_name, self.drag_gap
        self.drag_name = self.drag_gap = None
        self.canvas.delete("drop")
        if name is None or gap is None or name not in self.app.ribbon_order:
            return
        current = self.app.ribbon_order.index(name)
        self.app.MoveCustomToPosition(name, gap if gap <= current else gap - 1)

    def OnWheel(self, event):
        steps = -event.delta / 60
        self.Scroll(int(steps) or (1 if steps > 0 else -1))
        self.OnMotion(event)
        return "break"

    def Scroll(self, units):
        if len(self.names) * self.row_height > self.canvas.winfo_height():
            self.canvas.yview_scroll(units, "units")

    def WithFocused(self, function):
        if self.focus_name in self.names:
            function(self.focus_name)
        return "break"

    def MoveFocus(self, step):
        if self.names:
            if self.focus_name in self.names:
                index = self.names.index(self.focus_name) + step
            else:
                index = 0
            self.FocusRow(self.names[max(0, min(index, len(self.names) - 1))])
        return "break"

    def MoveFocusedCustom(self, step):
        name = self.focus_name
        if name in self.app.custom_ribbons and not self.query.strip():
            self.app.MoveCustomToPosition(name, self.app.ribbon_order.index(name) + step)
            self.FocusRow(name)
        return "break"

    def FocusRow(self, name):
        self.canvas.focus_set()
        self.focus_name = name
        self.Redraw()
        if name not in self.names:
            return
        top = self.names.index(name) * self.row_height
        total = max(1, len(self.names) * self.row_height)
        view_top = self.canvas.canvasy(0)
        view_height = self.canvas.winfo_height()
        if top < view_top:
            self.canvas.yview_moveto(top / total)
        elif top + self.row_height > view_top + view_height:
            self.canvas.yview_moveto((top + self.row_height * 1.5 - view_height) / total)

    def SetQuery(self, query):
        if query == self.query:
            return
        self.query = query
        self.hover_row = None
        self.canvas.yview_moveto(0)
        self.Redraw()


class RibbonRackBuilder:
    def __init__(self):

        self.settings = LoadSettings()
        THEME.update(THEMES[self.settings["mode"]])
        ctk.set_appearance_mode(self.settings["mode"])

        self.root = ctk.CTk()
        self.root.title(CONFIG["title"])
        self.root.geometry(CONFIG["size"])
        self.root.minsize(*CONFIG["minimum_size"])

        self.icon_file = "icon.ico"
        self.SetIcon()

        self.ribbon_vars = {name: ctk.BooleanVar(value=False) for name in RIBBON_NAMES}
        self.device_vars = {name: ctk.StringVar(value="x1") for name in DEVICE_CONFIG}
        self.lom_variant = ctk.StringVar(value="Legion of Merit")
        self.offset_var = ctk.BooleanVar(value=False)
        self.preset_vars = {name: ctk.BooleanVar(value=False) for name in PRESETS}
        self.base_ribbon_cache = {}
        self.device_cache = {}
        self.rendered_ribbon_cache = {}
        self.preview_signature = None
        self.preview_photo = None
        self.preview_after_id = None
        self.preview_zones = []
        self.preview_hover = None
        self.history = []
        self.logo_image = None
        self.logo_clicks = 0
        self.last_logo_click = 0
        self.rain_after_id = None
        self.rain_drops = []
        self.left_view = "RIBBONS"
        self.uniforms_unlocked = False
        self.uniform_var = ctk.BooleanVar(value=False)
        self.uniform_gender = "Male"
        self.uniform_rank = "E1"
        self.save_folder = DefaultSaveFolder()
        self.status_after_id = None
        self.custom_ribbons = {}
        self.custom_order = []
        self.custom_vars = {}
        self.custom_device_config = {}
        self.custom_device_vars = {}
        self.custom_save_after_id = None
        self.custom_positions = {}
        self.missing_custom_entries = []
        self.text_matches = {}
        self.text_after_id = None
        self.syncing_list = False
        self.nametape_text = ctk.StringVar(value="")
        self.nametape_text.trace_add("write", lambda *_args: self.OnNametapeChanged())
        self.LoadCustomRibbons()
        self.ribbon_vars.update({name: ctk.BooleanVar(value=False) for name in self.custom_order})
        self.custom_vars = {name: self.ribbon_vars[name] for name in self.custom_order}
        self.ribbon_order = self.BuildUnifiedRibbonOrder()

        self.BuildUi()
        self.RedrawPreview()
        self.root.withdraw()
        self.ShowStartupAnimation()

    def ShowStartupAnimation(self):
        """Lay out a rack of random ribbons one by one, then open the window."""
        splash = ctk.CTkToplevel(self.root)
        splash.overrideredirect(True)
        splash.configure(fg_color=THEME["background"])
        scale = splash._get_window_scaling()
        zoom = round(6 * scale)
        ribbon_width, ribbon_height = (size * zoom for size in self.ImageSize())
        column_gap, row_gap = round(6 * scale), round(8 * scale)

        if self.logo_image is not None:
            ctk.CTkLabel(splash, text="", image=self.logo_image).pack(pady=(22, 6))
        self.Label(splash, CONFIG["title"].upper(), 22, bold=True).pack()
        canvas = tk.Canvas(
            splash, width=ribbon_width * 3 + column_gap * 2,
            height=ribbon_height * 3 + row_gap * 2, bg=THEME["background"], highlightthickness=0
        )
        canvas.pack(pady=(18, 10))
        photos = []
        items = []
        for index, name in enumerate(random.sample(RIBBON_NAMES, 9)):
            row, column = divmod(index, 3)
            photo = ImageTk.PhotoImage(self.RibbonImage(name).resize(
                (ribbon_width, ribbon_height), Image.Resampling.NEAREST
            ))
            photos.append(photo)
            items.append(canvas.create_image(
                column * (ribbon_width + column_gap), row * (ribbon_height + row_gap),
                image=photo, anchor="nw", state="hidden"
            ))
        canvas.photos = photos
        random.shuffle(items)
        self.Label(splash, "Loading...", 12, "muted").pack()

        width, height = 440, 280
        x = (splash.winfo_screenwidth() - round(width * scale)) // 2
        y = (splash.winfo_screenheight() - round(height * scale)) // 2
        splash.geometry(f"{width}x{height}+{x}+{y}")

        def Reveal(index=0):
            if index < len(items) and splash.winfo_exists():
                canvas.itemconfigure(items[index], state="normal")
                self.root.after(75, Reveal, index + 1)
            else:
                self.root.after(600, Finish)

        def Finish():
            if splash.winfo_exists():
                splash.destroy()
            self.root.deiconify()
            self.root.lift()
            self.root.focus_force()

        self.root.after(100, Reveal)

    def OnLogoClick(self, event):
        quick = event.time - self.last_logo_click < 800
        self.logo_clicks = self.logo_clicks + 1 if quick else 1
        self.last_logo_click = event.time
        if self.logo_clicks >= 5:
            self.logo_clicks = 0
            self.UseSecretIcon()
            self.UnlockUniforms()
            self.StartRibbonRain()

    def UseSecretIcon(self):
        path = ResourcePath("yabadaba.ico")
        try:
            logo = LoadRgba(path)
        except (OSError, ValueError):
            return
        self.icon_file = "yabadaba.ico"
        self.SetIcon()
        new_image = ctk.CTkImage(light_image=logo, dark_image=logo, size=(52, 52))
        self.logo_label.configure(image=new_image)
        self.logo_image = new_image

    def StartRibbonRain(self):
        if self.rain_after_id is not None:
            return
        canvas = self.preview_canvas
        scale = self.ribbon_list.frame._get_widget_scaling()
        zoom = max(2, round(4 * scale))
        ribbon_width, ribbon_height = (size * zoom for size in self.ImageSize())
        width, height = canvas.winfo_width(), canvas.winfo_height()
        for name in random.sample(sorted(RIBBON_FILES), 40):
            photo = ImageTk.PhotoImage(self.RibbonImage(name).resize(
                (ribbon_width, ribbon_height), Image.Resampling.NEAREST
            ))
            x = random.randint(0, max(0, width - ribbon_width))
            y = -random.randint(ribbon_height, max(ribbon_height, height))
            item = canvas.create_image(x, y, anchor="nw", image=photo, tags="rain")
            self.rain_drops.append([item, y, random.uniform(5, 10) * scale, photo])
        self.ShowStatus("meow meow meow xx")
        self.StepRibbonRain()

    def StepRibbonRain(self):
        canvas = self.preview_canvas
        height = canvas.winfo_height()
        for drop in self.rain_drops:
            drop[1] += drop[2]
            canvas.move(drop[0], 0, drop[2])
        if any(drop[1] < height for drop in self.rain_drops):
            self.rain_after_id = self.root.after(30, self.StepRibbonRain)
        else:
            self.StopRibbonRain()

    def StopRibbonRain(self):
        if self.rain_after_id is not None:
            self.root.after_cancel(self.rain_after_id)
            self.rain_after_id = None
        self.preview_canvas.delete("rain")
        self.rain_drops = []

    def SetIcon(self):
        path = ResourcePath(self.icon_file)
        if not os.path.exists(path):
            return
        try:
            self.root.iconbitmap(path)
        except tk.TclError:
            try:
                self._icon_image = ImageTk.PhotoImage(LoadRgba(path))
                self.root.iconphoto(False, self._icon_image)
            except Exception:
                pass

    def Button(self, parent, text, command, primary=False, width=80, height=32, size=14, **options):
        return ctk.CTkButton(
            parent, text=text, command=command, width=width, height=height, corner_radius=4,
            fg_color=THEME["accent"] if primary else THEME["button"],
            hover_color=THEME["accent_hover"] if primary else THEME["button_hover"],
            text_color=THEME["on_accent"] if primary else THEME["text"],
            font=ctk.CTkFont(FONT, size, "bold" if primary else "normal"), **options
        )

    def Label(self, parent, text="", size=13, color="text", bold=False, **options):
        return ctk.CTkLabel(
            parent, text=text, text_color=THEME[color],
            font=ctk.CTkFont(FONT, size, "bold" if bold else "normal"), **options
        )

    def Segmented(self, parent, values, command=None, size=13, bold=False):
        return ctk.CTkSegmentedButton(
            parent, values=values, command=command, height=34, corner_radius=4,
            font=ctk.CTkFont(FONT, size, "bold" if bold else "normal"),
            fg_color=THEME["field"], unselected_color=THEME["field"],
            unselected_hover_color=THEME["hover"], selected_color=THEME["active"],
            selected_hover_color=THEME["active_hover"], text_color=THEME["text"]
        )

    def Switch(self, parent, text, variable, command):
        return ctk.CTkSwitch(
            parent, text=text, variable=variable, command=command,
            font=ctk.CTkFont(FONT, 14), text_color=THEME["text"], fg_color=THEME["line"],
            progress_color=THEME["accent"], button_color=THEME["knob"],
            button_hover_color=THEME["knob"]
        )

    def Entry(self, parent, placeholder=None, **options):
        return ctk.CTkEntry(
            parent, placeholder_text=placeholder, corner_radius=4, border_width=1,
            fg_color=THEME["field"], border_color=THEME["line"], text_color=THEME["text"],
            placeholder_text_color=THEME["muted"], font=ctk.CTkFont(FONT, 14), **options
        )

    def BuildUi(self):
        self.root.configure(fg_color=THEME["background"])
        self.root.grid_columnconfigure(0, weight=1, uniform="panels")
        self.root.grid_columnconfigure(1, weight=1, uniform="panels")
        self.root.grid_rowconfigure(1, weight=1)

        header = ctk.CTkFrame(self.root, fg_color="transparent")
        header.grid(row=0, column=0, columnspan=2, sticky="ew", padx=16, pady=(12, 8))
        logo_path = ResourcePath(self.icon_file)
        if os.path.isfile(logo_path):
            logo = LoadRgba(logo_path)
            self.logo_image = ctk.CTkImage(light_image=logo, dark_image=logo, size=(52, 52))
            self.logo_label = ctk.CTkLabel(header, text="", image=self.logo_image)
            self.logo_label.pack(side="left", padx=(0, 12))
            self.logo_label.bind("<Button-1>", self.OnLogoClick)
        self.Label(header, "USAR RIBBON RACK BUILDER", 22, bold=True).pack(side="left")
        self.Button(
            header, "Light mode" if self.settings["mode"] == "dark" else "Dark mode",
            self.ToggleMode, width=100
        ).pack(side="right", padx=(12, 0))
        self.Label(
            header, f"{VERSION}  |  Maintained by @iDatMelon and Claude", 12, "muted"
        ).pack(side="right")

        self.BuildLeftPanel()
        self.BuildRightPanel()
        self.BindShortcuts()
        self.ShowLeftView("RIBBONS")

    def BuildLeftPanel(self):
        panel = self.left_panel = ctk.CTkFrame(self.root, corner_radius=6, fg_color=THEME["panel"])
        panel.grid(row=1, column=0, sticky="nsew", padx=(12, 6), pady=(0, 12))
        panel.grid_columnconfigure(0, weight=1)
        panel.grid_rowconfigure(2, weight=1)

        self.view_switch = self.Segmented(
            panel, ["RIBBONS", "LIST", "CUSTOM", "NAMETAPE"], self.OnTabClick, 14, bold=True
        )
        self.view_switch.grid(row=0, column=0, sticky="ew", padx=12, pady=(12, 8))

        self.actions = ctk.CTkFrame(panel, fg_color="transparent")
        self.actions.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 8))
        for text, command, width in (
            ("Select all", self.SelectAll, 84),
            ("Clear", self.DeselectAll, 62),
            ("Reset counts", self.ResetDevices, 104),
            ("Undo", self.Undo, 62),
        ):
            self.Button(self.actions, text, command, width=width).pack(side="left", padx=(0, 6))

        self.ribbons_view = ctk.CTkFrame(panel, fg_color="transparent")
        self.ribbons_view.grid_columnconfigure(1, weight=1)
        self.Label(self.ribbons_view, "Search", 14).grid(row=0, column=0, padx=(2, 10), pady=(0, 8))
        self.ribbons_view.grid_rowconfigure(1, weight=1)
        self.search_entry = self.Entry(self.ribbons_view, height=36)
        self.search_entry.grid(row=0, column=1, sticky="ew", pady=(0, 8))
        self.search_entry.bind("<KeyRelease>", lambda _event: self.OnSearch())
        self.search_entry.bind("<Return>", self.OnSearchEnter)
        self.search_entry.bind("<Escape>", lambda _event: self.ClearSearch())
        self.search_entry.bind("<Down>", lambda _event: self.ribbon_list.MoveFocus(1))
        self.ribbon_list = RibbonListView(self.ribbons_view, self)
        self.ribbon_list.frame.grid(row=1, column=0, columnspan=2, sticky="nsew")

        self.list_frame = ctk.CTkFrame(panel, fg_color="transparent")
        self.list_frame.grid_columnconfigure(0, weight=1)
        self.list_frame.grid_rowconfigure(0, weight=1)
        self.list_textbox = ctk.CTkTextbox(
            self.list_frame, wrap="none", undo=True, corner_radius=4, border_width=1,
            fg_color=THEME["field"], border_color=THEME["line"], text_color=THEME["text"],
            scrollbar_button_color=THEME["line"], scrollbar_button_hover_color=THEME["muted"],
            font=ctk.CTkFont(FONT, 15)
        )
        self.list_textbox.grid(row=0, column=0, sticky="nsew")
        self.list_textbox.bind("<<Modified>>", self.OnRibbonListModified)
        self.list_status = self.Label(
            self.list_frame, size=13, anchor="w", justify="left", wraplength=400
        )
        self.list_status.grid(row=1, column=0, sticky="ew", pady=(6, 0))

        self.BuildCustomForm(panel)
        self.BuildNametapeForm(panel)
        self.left_views = {
            "RIBBONS": self.ribbons_view,
            "LIST": self.list_frame,
            "CUSTOM": self.custom_form,
            "NAMETAPE": self.nametape_form,
        }
        for view in self.left_views.values():
            view.grid(row=2, column=0, sticky="nsew", padx=12, pady=(0, 12))
            view.grid_remove()
        if self.uniforms_unlocked:
            self.AddUniformTab()

    def BuildCustomForm(self, panel):
        self.custom_path = ""
        form = self.custom_form = ctk.CTkFrame(panel, fg_color="transparent")
        form.grid_columnconfigure(0, weight=1)
        self.Label(form, "Image", 14, bold=True).grid(
            row=0, column=0, sticky="w", pady=(4, 4)
        )
        picker = ctk.CTkFrame(form, fg_color=THEME["field"], corner_radius=4)
        picker.grid(row=1, column=0, sticky="ew")
        self.Button(picker, "Choose PNG", self.ChooseCustomImage, width=110).pack(
            side="left", padx=12, pady=16
        )
        self.custom_image = None
        self.custom_preview = self.Label(picker)
        self.ShowCustomImage(None)
        self.custom_preview.pack(side="left", padx=(4, 12))
        self.Label(form, "Name", 14, bold=True).grid(row=2, column=0, sticky="w", pady=(16, 4))
        self.custom_name = self.Entry(form, height=36)
        self.custom_name.grid(row=3, column=0, sticky="ew")
        self.custom_name.bind("<Return>", lambda _event: self.SubmitCustomRibbon())
        self.Label(form, "Devices", 14, bold=True).grid(
            row=4, column=0, sticky="w", pady=(16, 4)
        )
        self.custom_device = self.Segmented(form, ["None", "Leaves", "Deployment", "Other Stars"])
        self.custom_device.set("None")
        self.custom_device.grid(row=5, column=0, sticky="ew")
        self.Button(form, "Add ribbon", self.SubmitCustomRibbon, primary=True, height=38).grid(
            row=6, column=0, sticky="ew", pady=(20, 6)
        )
        self.custom_message = self.Label(form, size=13, color="danger", anchor="w", justify="left", wraplength=400)
        self.custom_message.grid(row=7, column=0, sticky="ew")

    def BuildNametapeForm(self, panel):
        form = self.nametape_form = ctk.CTkFrame(panel, fg_color="transparent")
        form.grid_columnconfigure(0, weight=1)
        self.Label(form, "Name", 14, bold=True).grid(row=0, column=0, sticky="w", pady=(4, 4))
        self.nametape_entry = self.Entry(form, height=36, textvariable=self.nametape_text)
        self.nametape_entry.grid(row=1, column=0, sticky="ew")
        self.nametape_entry.bind("<Return>", lambda _event: self.CopyNametape())
        preview = ctk.CTkFrame(form, fg_color=THEME["preview"], corner_radius=4)
        preview.grid(row=2, column=0, sticky="ew", pady=(16, 0))
        self.nametape_preview = self.Label(preview)
        self.nametape_preview.pack(padx=12, pady=28)
        self.nametape_button = self.Button(
            form, "Copy nametape", self.CopyNametape, primary=True, height=38
        )
        self.nametape_button.grid(row=3, column=0, sticky="ew", pady=(16, 6))
        self.nametape_message = self.Label(
            form, size=13, anchor="w", justify="left", wraplength=400
        )
        self.nametape_message.grid(row=4, column=0, sticky="ew")
        self.UpdateNametape()

    def UnlockUniforms(self):
        if not self.uniforms_unlocked:
            self.uniforms_unlocked = True
            self.AddUniformTab()
            self.uniform_switch.pack(side="right")

    def AddUniformTab(self):
        self.view_switch.configure(values=[*self.left_views, "UNIFORMS"])
        self.view_switch.set(self.left_view)
        form = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        form.grid(row=2, column=0, sticky="nsew", padx=12, pady=(0, 12))
        form.grid_columnconfigure(0, weight=1)
        self.left_views["UNIFORMS"] = form
        gender = self.Segmented(form, ["Male", "Female"], self.SetUniformGender)
        gender.set(self.uniform_gender)
        gender.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        self.BuildRankGrid(form)
        form.grid_remove()

    def BuildRankGrid(self, form):
        columns = 6
        grid = ctk.CTkFrame(form, fg_color="transparent")
        grid.grid(row=1, column=0, sticky="ew")
        grid.grid_columnconfigure(tuple(range(columns)), weight=1, uniform="ranks")
        self.rank_buttons = {}
        scale = grid._get_widget_scaling()
        for index, (rank, (short, _title)) in enumerate(UNIFORM_RANKS.items()):
            try:
                insignia = RankInsignia(rank)
            except (OSError, ValueError):
                insignia = None
            image = None
            if insignia is not None:
                zoom = max(1, round((1 if rank in GENERAL_RANKS else 1.6) * scale))
                size = (insignia.width * zoom, insignia.height * zoom)
                image = ctk.CTkImage(
                    insignia.resize(size, Image.Resampling.NEAREST),
                    size=(size[0] / scale, size[1] / scale)
                )
            button = self.Button(
                grid, short, lambda r=rank: self.SetUniformRank(r), width=40,
                height=58, size=12, image=image, compound="top"
            )
            button.grid(row=index // columns, column=index % columns, sticky="nsew", padx=2, pady=2)
            self.rank_buttons[rank] = button
        self.ShowRank()

    def ShowRank(self):
        for rank, button in self.rank_buttons.items():
            selected = rank == self.uniform_rank
            button.configure(
                fg_color=THEME["accent"] if selected else THEME["button"],
                hover_color=THEME["accent_hover"] if selected else THEME["button_hover"],
                text_color=THEME["on_accent"] if selected else THEME["text"]
            )

    def SetUniformGender(self, gender):
        self.uniform_gender = gender
        self.ShowUniform()

    def SetUniformRank(self, rank):
        self.uniform_rank = rank
        self.ShowRank()
        self.ShowUniform()

    def ShowUniform(self):
        self.uniform_var.set(True)
        self.OnUniformSwitch()

    def OnUniformSwitch(self):
        self.copy_button.configure(text="Copy uniform" if self.uniform_var.get() else "Copy image")
        self.UpdateHeading()
        self.DrawPreview()

    def BuildUniformImage(self):
        uniform = UniformTemplate(self.uniform_gender, self.uniform_rank)
        rack = self.BuildRackImage()
        if rack is not None:
            left, bottom = UNIFORM_RACK
            uniform.alpha_composite(rack, (left, max(0, bottom - rack.height)))
        if self.nametape_image is not None:
            uniform.alpha_composite(self.nametape_image, UNIFORM_NAMETAPE[:2])
        return uniform

    def RackRowCount(self):
        return len(self.MakeRows(self.ActiveRibbons(), offset=self.offset_var.get()))

    def DrawUniform(self, width, height):
        canvas = self.preview_canvas
        try:
            uniform = self.BuildUniformImage().crop(UNIFORM_CHEST)
        except (OSError, ValueError):
            canvas.create_text(
                width // 2, height // 2, text="Uniform template missing.",
                fill=THEME["danger"], font=(FONT, 13)
            )
            return
        zoom = max(1, min(width // uniform.width, height // uniform.height))
        self.preview_photo = ImageTk.PhotoImage(
            uniform.resize((uniform.width * zoom, uniform.height * zoom), Image.Resampling.NEAREST)
        )
        left = (width - uniform.width * zoom) // 2
        top = (height - uniform.height * zoom) // 2
        canvas.create_image(left, top, anchor="nw", image=self.preview_photo)

        ribbon_width, ribbon_height = self.ImageSize()
        per_row = CONFIG["ribbons_per_row"]
        rows = self.RackRowCount() or 3
        rack_left, rack_bottom = UNIFORM_RACK
        rack_box = (
            rack_left, max(UNIFORM_CHEST[1], rack_bottom - rows * ribbon_height),
            rack_left + per_row * ribbon_width, rack_bottom
        )
        for name, box in (("NAMETAPE", UNIFORM_NAMETAPE), ("RIBBONS", rack_box)):
            x1, x2 = (left + (x - UNIFORM_CHEST[0]) * zoom for x in (box[0], box[2]))
            y1, y2 = (top + (y - UNIFORM_CHEST[1]) * zoom for y in (box[1], box[3]))
            self.preview_zones.append((x1, y1, x2, y2, name))

    def ExportImage(self):
        if not self.uniform_var.get():
            rack = self.BuildRackImage()
            return rack, "" if rack else "No ribbons selected."
        try:
            uniform = self.BuildUniformImage()
        except (OSError, ValueError):
            return None, "Uniform template missing."
        if self.nametape_image is None and self.nametape_text.get().strip():
            return uniform, " Nametape left blank: check the name."
        if self.RackRowCount() > UNIFORM_MAX_ROWS:
            return uniform, " RACK GOES OVER SHOULDER"
        return uniform, ""

    def OnNametapeChanged(self):
        self.UpdateNametape()
        self.SchedulePreview()

    def ShowNametapeMessage(self, message, error=False):
        self.nametape_message.configure(
            text=message, text_color=THEME["danger"] if error else THEME["good"]
        )

    def UpdateNametape(self):
        """Redraw the nametape preview. A name that cannot be drawn turns copying off."""
        self.nametape_image = None
        try:
            image = BuildNametape(self.nametape_text.get())
        except (OSError, ValueError) as exc:
            message = str(exc) if isinstance(exc, ValueError) else "Nametape image missing."
            self.ShowNametapeMessage(message, error=True)
            self.nametape_button.configure(state="disabled")
            return
        self.ShowNametapeMessage("")
        has_text = bool(self.nametape_text.get().strip())
        self.nametape_button.configure(state="normal" if has_text else "disabled")
        if has_text:
            self.nametape_image = image
        scale = self.nametape_preview._get_widget_scaling()
        zoom = max(1, round(NAMETAPE_ZOOM * scale))
        size = (image.width * zoom, image.height * zoom)
        self.nametape_photo = ctk.CTkImage(
            image.resize(size, Image.Resampling.NEAREST), size=(size[0] / scale, size[1] / scale)
        )
        self.nametape_preview.configure(image=self.nametape_photo)

    def CopyNametape(self):
        if self.nametape_image is None:
            if not self.nametape_text.get().strip():
                self.ShowNametapeMessage("Enter a name.", error=True)
            return
        try:
            self.CopyImageToClipboard(self.nametape_image)
            self.ShowNametapeMessage("Copied. Paste it anywhere with Ctrl+V.")
        except (OSError, RuntimeError):
            self.ShowNametapeMessage("Copy failed.", error=True)

    def BuildRightPanel(self):
        panel = ctk.CTkFrame(self.root, corner_radius=6, fg_color=THEME["panel"])
        panel.grid(row=1, column=1, sticky="nsew", padx=(6, 12), pady=(0, 12))
        panel.grid_columnconfigure(0, weight=1)
        panel.grid_rowconfigure(1, weight=1)

        top = ctk.CTkFrame(panel, fg_color="transparent")
        top.grid(row=0, column=0, sticky="ew", padx=12, pady=(12, 8))
        self.selection_label = self.Label(top, "0 ribbons", 18, bold=True, height=34)
        self.selection_label.pack(side="left")
        self.Switch(top, "Offset rows", self.offset_var, self.RedrawPreview).pack(side="right")

        self.preview_canvas = tk.Canvas(panel, bg=THEME["preview"], highlightthickness=0, bd=0)
        self.preview_canvas.grid(row=1, column=0, sticky="nsew", padx=12)
        self.preview_canvas.bind("<Configure>", lambda _event: self.SchedulePreview())
        self.preview_canvas.bind("<Motion>", self.OnPreviewMotion)
        self.preview_canvas.bind("<Leave>", lambda _event: self.SetPreviewHover(None))
        self.preview_canvas.bind("<Button-1>", self.OnPreviewClick)

        quick = ctk.CTkFrame(panel, fg_color="transparent")
        quick.grid(row=2, column=0, sticky="ew", padx=12, pady=(10, 0))
        self.Label(quick, "Quick add", 13, "muted").pack(side="left", padx=(0, 10))
        for name in PRESETS:
            ctk.CTkCheckBox(
                quick, text=re.sub(" Ribbons?$", "", name), width=0,
                variable=self.preset_vars[name],
                command=lambda n=name: self.TogglePreset(n),
                checkbox_width=22, checkbox_height=22, corner_radius=3, border_width=2,
                fg_color=THEME["accent"], hover_color=THEME["accent_hover"],
                border_color=THEME["muted"], checkmark_color=THEME["on_accent"],
                text_color=THEME["text"], font=ctk.CTkFont(FONT, 14)
            ).pack(side="left", padx=(0, 14))

        self.uniform_switch = self.Switch(quick, "Uniform", self.uniform_var, self.OnUniformSwitch)
        if self.uniforms_unlocked:
            self.uniform_switch.pack(side="right")

        export = ctk.CTkFrame(panel, fg_color="transparent")
        export.grid(row=3, column=0, sticky="ew", padx=12, pady=(10, 0))
        export.grid_columnconfigure(0, weight=1)
        self.filename_entry = self.Entry(export, "File name", height=40, width=120)
        self.filename_entry.grid(row=0, column=0, sticky="ew", padx=(0, 6))
        self.filename_entry.bind("<Return>", lambda _event: self.SaveRack())
        self.Button(export, "Save", self.SaveRack, height=40, width=64).grid(row=0, column=1, padx=(0, 6))
        self.Button(export, "Save as", self.SaveRackAs, height=40, width=74).grid(row=0, column=2, padx=(0, 6))
        self.copy_button = self.Button(
            export, "Copy uniform" if self.uniform_var.get() else "Copy image", self.CopyRack, primary=True, height=40, width=120
        )
        self.copy_button.grid(row=0, column=3)

        status = ctk.CTkFrame(panel, fg_color="transparent", height=30)
        status.grid(row=4, column=0, sticky="ew", padx=12, pady=(6, 8))
        status.grid_propagate(False)
        status.grid_columnconfigure(0, weight=1)
        self.status_label = self.Label(status, size=12, anchor="w")
        self.status_label.grid(row=0, column=0, sticky="ew")
        self.folder_button = self.Button(status, "Show in folder", self.ShowSavedFile, height=26, width=110)
        self.saved_path = None
        self.ClearStatus()

    def BindShortcuts(self):
        def OnUndo(event):
            if not isinstance(event.widget, tk.Text):
                self.Undo()

        def OnCopy(event):
            widget = event.widget
            if widget is not self.search_entry._entry:
                if isinstance(widget, tk.Entry) and widget.selection_present():
                    return
                if isinstance(widget, tk.Text) and widget.tag_ranges("sel"):
                    return
            if self.left_view == "NAMETAPE":
                self.CopyNametape()
            else:
                self.CopyRack()

        self.root.bind("<Control-f>", lambda _event: self.FocusSearch())
        self.root.bind("<Control-s>", lambda _event: self.SaveRack())
        self.root.bind("<Control-z>", OnUndo)
        self.root.bind("<Control-c>", OnCopy)

    def OnTabClick(self, view):
        self.ShowLeftView(view)
        if view == "UNIFORMS":
            self.ShowUniform()

    def ShowLeftView(self, view):
        self.left_view = view
        self.view_switch.set(view)
        for name, frame in self.left_views.items():
            if name == view:
                frame.grid()
            else:
                frame.grid_remove()
        if view in ("RIBBONS", "LIST"):
            self.actions.grid()
        else:
            self.actions.grid_remove()
        if view == "LIST":
            self.list_textbox.focus_set()
        elif view == "RIBBONS":
            self.search_entry.focus_set()
        elif view == "NAMETAPE":
            self.nametape_entry.focus_set()
        elif view == "UNIFORMS":
            self.root.focus_set()

    def ToggleMode(self):
        mode = "light" if self.settings["mode"] == "dark" else "dark"
        self.settings["mode"] = mode
        self.root.after(1, self.RebuildUi)

    def RebuildUi(self):
        """Rebuild the window in the current theme, keeping everything in it."""
        if self.text_after_id is not None:
            self.ApplyRibbonList()
        text = self.list_textbox.get("1.0", "end-1c")
        filename = self.filename_entry.get()
        search = self.search_entry.get()
        custom_name = self.custom_name.get()
        custom_path = self.custom_path
        custom_device = self.custom_device.get()
        view = self.left_view
        if self.status_after_id is not None:
            self.root.after_cancel(self.status_after_id)
            self.status_after_id = None
        if self.preview_after_id is not None:
            self.root.after_cancel(self.preview_after_id)
            self.preview_after_id = None
        self.StopRibbonRain()
        self.ribbon_list.CancelTimers()
        for child in self.root.winfo_children():
            child.destroy()
        THEME.update(THEMES[self.settings["mode"]])
        ctk.set_appearance_mode(self.settings["mode"])
        self.preview_signature = None
        self.preview_hover = None
        self.preview_zones = []
        self.BuildUi()
        if filename:
            self.filename_entry.insert(0, filename)
        if search:
            self.search_entry.insert(0, search)
            self.OnSearch()
        if custom_path:
            self.SetCustomImage(custom_path)
            self.custom_name.delete(0, "end")
        if custom_name:
            self.custom_name.insert(0, custom_name)
        self.custom_device.set(custom_device)
        self.SetListText(text)
        self.ReadRibbonList(self.custom_order)
        self.RedrawPreview()
        self.ShowLeftView(view)
        try:
            SaveSettings(self.settings)
        except OSError:
            self.ShowStatus("Could not save settings.", error=True)

    def FilterRibbons(self, query):
        query = COUNT_TEXT.sub(" ", query).strip()
        if not query:
            return list(self.ribbon_order)
        words = re.sub("['\u2019`]", "", query.lower()).split()
        found = [
            name for name in self.ribbon_order
            if all(word in name.lower().replace("'", "") for word in words)
        ]
        best = MatchRibbonName(query, self.custom_order)
        if best is not None:
            best = BaseRibbonName(best)
            if best in self.ribbon_order:
                found = [best] + [name for name in found if name != best]
        return found

    def OnSearch(self):
        self.ribbon_list.SetQuery(self.search_entry.get())

    def OnSearchEnter(self, _event=None):
        self.OnSearch()
        text = self.search_entry.get()
        if not text.strip() or not self.ribbon_list.names:
            return "break"
        name = self.ribbon_list.names[0]
        parsed = ParseRibbonEntry(text, self.custom_order)
        count = parsed[1] if parsed and COUNT_TEXT.search(text) else None
        variant = parsed[0] if parsed and parsed[0] in LOM_VARIANTS else None
        if variant is not None and BaseRibbonName(variant) == name:
            selected = count is not None or variant not in self.ActiveRibbons()
            self.SetRibbonFromText(variant, selected, count or 1)
            self.RedrawPreview()
        elif count is None:
            self.ToggleRibbon(name)
        else:
            self.SetRibbonFromText(name, True, count)
            self.RedrawPreview()
        self.ShowStatus(f"{'Added' if self.ribbon_vars[name].get() else 'Removed'} {name}")
        self.search_entry.select_range(0, "end")
        return "break"

    def ClearSearch(self):
        self.search_entry.delete(0, "end")
        self.ribbon_list.SetQuery("")

    def FocusSearch(self):
        self.ShowLeftView("RIBBONS")
        self.search_entry.select_range(0, "end")
        return "break"

    def ToggleRibbon(self, name):
        self.ribbon_vars[name].set(not self.ribbon_vars[name].get())
        self.RedrawPreview()

    def DeviceVar(self, name):
        base_name = BaseRibbonName(name)
        source = self.custom_device_vars if base_name in self.custom_ribbons else self.device_vars
        return source.get(base_name)

    def DeviceCount(self, name):
        variable = self.DeviceVar(name)
        if variable is None or self.MaxDeviceCount(name) == 1:
            return 1
        return int(variable.get()[1:])

    def StepDevice(self, name, step):
        maximum = self.MaxDeviceCount(name)
        count = max(1, min(self.DeviceCount(name) + step, maximum))
        if maximum == 1 or not self.ribbon_vars[name].get() or count == self.DeviceCount(name):
            return
        self.DeviceVar(name).set(f"x{count}")
        if name in self.custom_ribbons:
            self.ChangeCustomDeviceCount()
        else:
            self.RedrawPreview()

    def CurrentSelection(self):
        return {name: self.DeviceCount(name) for name in self.ActiveRibbons()}

    def RecordHistory(self):
        state = self.CurrentSelection()
        text = self.list_textbox.get("1.0", "end-1c")
        if self.history and self.history[-1][0] == state:
            self.history[-1] = (state, text)
            return
        self.history.append((state, text))
        del self.history[:-100]

    def RemoveFromHistory(self, deleted_name):
        """Drop a deleted custom ribbon from every undo step."""
        ranks = {name: index for index, name in enumerate(self.ribbon_order)}
        custom_names = [*self.custom_order, deleted_name]
        history = []
        for state, text in self.history:
            if deleted_name in state:
                state = {name: count for name, count in state.items() if name != deleted_name}
                text = UpdateRibbonListText(
                    text, state,
                    lambda name: ranks.get(BaseRibbonName(name), len(ranks)), custom_names
                )
            if history and history[-1][0] == state:
                history[-1] = (state, text)
            else:
                history.append((state, text))
        self.history = history

    def Undo(self):
        if self.text_after_id is not None:
            self.ApplyRibbonList()
        if len(self.history) < 2:
            self.ShowStatus("Nothing to undo.")
            return
        self.history.pop()
        state, text = self.history[-1]
        for variable in self.ribbon_vars.values():
            variable.set(False)
        for name, count in state.items():
            self.SetRibbonFromText(name, True, count)
        self.SetListText(text)
        self.text_matches = self.ReadRibbonList(self.custom_order)
        self.RedrawPreview()
        self.ShowStatus("Undid the last change.")

    def OnRibbonListModified(self, _event=None):
        if self.syncing_list or not self.list_textbox.edit_modified():
            return
        self.list_textbox.edit_modified(False)
        if self.text_after_id is not None:
            self.root.after_cancel(self.text_after_id)
        self.text_after_id = self.root.after(250, self.ApplyRibbonList)

    def MaxDeviceCount(self, name):
        base_name = BaseRibbonName(name)
        configs = self.custom_device_config if base_name in self.custom_ribbons else DEVICE_CONFIG
        config = configs.get(base_name)
        return config[1] if config else 1

    def ReadRibbonList(self, custom_names):
        matches, unknown = ParseRibbonList(self.list_textbox.get("1.0", "end-1c"), custom_names)
        matches = {
            name: max(1, min(count, self.MaxDeviceCount(name)))
            for name, count in matches.items()
        }
        self.ShowListStatus(unknown)
        return matches

    def ApplyRibbonList(self):
        """Paste list -> ribbons."""
        if self.text_after_id is not None:
            self.root.after_cancel(self.text_after_id)
            self.text_after_id = None
        matches = self.ReadRibbonList(self.custom_order)
        previous = self.text_matches
        removed = set()
        for name in previous:
            if name not in matches:
                self.SetRibbonFromText(name, False, 1)
                removed.add(BaseRibbonName(name))
        for name, count in matches.items():
            if previous.get(name) != count or BaseRibbonName(name) in removed:
                self.SetRibbonFromText(name, True, count)
        self.text_matches = matches
        self.syncing_list = True
        try:
            self.RedrawPreview()
        finally:
            self.syncing_list = False

    def SyncRibbonList(self):
        """Ribbons -> paste list."""
        if self.syncing_list:
            return
        if self.text_after_id is not None:
            self.ApplyRibbonList()
        wanted = self.CurrentSelection()
        if wanted == self.text_matches:
            return

        custom_names = list(self.custom_order) + [
            name for name in self.text_matches
            if name not in RIBBON_FILES and name not in self.custom_ribbons
        ]
        ranks = {name: index for index, name in enumerate(self.ribbon_order)}
        old_text = self.list_textbox.get("1.0", "end-1c")
        new_text = UpdateRibbonListText(
            old_text, wanted,
            lambda name: ranks.get(BaseRibbonName(name), len(ranks)), custom_names
        )
        if new_text != old_text:
            self.SetListText(new_text)
        self.text_matches = self.ReadRibbonList(self.custom_order)

    def SetListText(self, text):
        self.syncing_list = True
        try:
            scroll_position = self.list_textbox.yview()[0]
            self.list_textbox.delete("1.0", "end")
            self.list_textbox.insert("1.0", text)
            self.list_textbox.yview_moveto(scroll_position)
            self.list_textbox.edit_modified(False)
        finally:
            self.syncing_list = False

    def ShowListStatus(self, unknown):
        if unknown:
            shown = ", ".join(unknown[:3])
            if len(unknown) > 3:
                shown += f" (+{len(unknown) - 3} more)"
            self.list_status.configure(
                text=f"Not recognized: {shown}", text_color=THEME["danger"]
            )
        else:
            self.list_status.configure(text="")

    def SetRibbonFromText(self, name, selected, count):
        base_name = BaseRibbonName(name)
        if base_name not in self.ribbon_vars:
            return
        self.ribbon_vars[base_name].set(selected)
        if base_name == "Legion of Merit":
            self.lom_variant.set(name if selected else base_name)
        if base_name in self.custom_ribbons:
            config = self.custom_device_config.get(base_name)
            device_var = self.custom_device_vars.get(base_name)
        else:
            config = DEVICE_CONFIG.get(base_name)
            device_var = self.device_vars.get(base_name)
        if config is not None and device_var is not None:
            value = f"x{max(1, min(count, config[1]))}"
            if value != device_var.get():
                device_var.set(value)
                if base_name in self.custom_ribbons:
                    self.ScheduleCustomSave()

    def ScheduleCustomSave(self):
        if self.custom_save_after_id is None:
            self.custom_save_after_id = self.root.after_idle(self.SaveCustomCounts)

    def SaveCustomCounts(self):
        self.custom_save_after_id = None
        try:
            self.SaveCustomRibbons()
        except (OSError, ValueError):
            self.ShowStatus("Could not save count.", error=True)

    def ClearRibbonList(self):
        self.list_textbox.delete("1.0", "end")
        self.ApplyRibbonList()

    def BuildUnifiedRibbonOrder(self):
        order = sorted(RIBBON_NAMES, key=self.PrecedenceKey)
        for name in sorted(
            self.custom_order,
            key=lambda custom_name: self.custom_positions.get(custom_name, len(order))
        ):
            position = self.custom_positions.get(name, len(order))
            order.insert(max(0, min(position, len(order))), name)
        return order

    def CustomManifestPath(self):
        return os.path.join(CustomRibbonDataDir(), "custom_ribbons.json")

    def LoadCustomRibbons(self):
        manifest_path = self.CustomManifestPath()
        if not os.path.isfile(manifest_path):
            return
        try:
            with open(manifest_path, "r", encoding="utf-8") as manifest:
                data = json.load(manifest)
        except OSError:
            return
        except ValueError:
            try:
                shutil.copy2(manifest_path, manifest_path + ".bak")
            except OSError:
                pass
            return

        if not isinstance(data, dict):
            return
        entries = data.get("ribbons", [])
        if not isinstance(entries, list):
            return
        for entry_index, entry in enumerate(entries):
            if not isinstance(entry, dict):
                continue
            name = entry.get("name")
            filename = entry.get("filename")
            if not isinstance(name, str) or not isinstance(filename, str):
                continue
            if name in RIBBON_FILES or name in self.custom_ribbons:
                continue
            directory = os.path.realpath(CustomRibbonDataDir())
            path = os.path.realpath(os.path.join(directory, filename))
            try:
                if os.path.commonpath([directory, path]) != directory:
                    continue
            except ValueError:
                continue
            if not os.path.isfile(path):
                self.missing_custom_entries.append(entry)
            else:
                self.custom_ribbons[name] = path
                self.custom_order.append(name)
                device_type = entry.get("device_type")
                device_count = entry.get("device_count", 1)
                self.custom_device_vars[name] = ctk.StringVar(value="x1")
                if (
                    isinstance(device_type, str)
                    and device_type in CUSTOM_DEVICE_TYPES
                    and device_type != "None"
                ):
                    folder, maximum = CUSTOM_DEVICE_TYPES[device_type]
                    device_count = max(1, min(int(device_count) if isinstance(device_count, int) else 1, maximum))
                    self.custom_device_config[name] = (folder, maximum)
                    self.custom_device_vars[name] = ctk.StringVar(value=f"x{device_count}")
                else:
                    self.custom_device_config.pop(name, None)
                position = entry.get("position")
                self.custom_positions[name] = (
                    position if isinstance(position, int) and position >= 0
                    else len(RIBBON_NAMES) + entry_index
                )

    def SaveCustomRibbons(self):
        directory = CustomRibbonDataDir()
        os.makedirs(directory, exist_ok=True)
        entries = []
        for name in self.custom_order:
            config = self.custom_device_config.get(name)
            device_type = next(
                (
                    label for label, (folder, _) in CUSTOM_DEVICE_TYPES.items()
                    if config is not None and folder == config[0]
                ),
                "None",
            )
            device_var = self.custom_device_vars.get(name)
            device_count = int(device_var.get()[1:]) if device_var is not None else 1
            entries.append({
                "name": name,
                "filename": os.path.basename(self.custom_ribbons[name]),
                "position": self.ribbon_order.index(name),
                "device_type": device_type,
                "device_count": device_count,
            })
        entries.extend(
            entry for entry in self.missing_custom_entries
            if entry["name"] not in self.custom_ribbons
        )
        data = {"ribbons": entries}
        manifest_path = self.CustomManifestPath()
        temporary_path = manifest_path + ".tmp"
        with open(temporary_path, "w", encoding="utf-8") as manifest:
            json.dump(data, manifest, indent=2)
        os.replace(temporary_path, manifest_path)

    def ShowFormMessage(self, message):
        self.custom_message.configure(text=message)

    def CheckCustomImage(self, path):
        """Return an error message, or None if the image is usable."""
        try:
            with Image.open(path) as source:
                if source.format != "PNG":
                    return "Not a PNG."
                if source.size != CONFIG["ribbon_size"]:
                    width, height = CONFIG["ribbon_size"]
                    return f"Image must be {width}x{height}."
                source.load()
        except (OSError, ValueError):
            return "Could not open image."
        return None

    def ChooseCustomImage(self):
        path = filedialog.askopenfilename(
            title="Choose ribbon PNG", parent=self.root, filetypes=[("PNG ribbon image", "*.png")]
        )
        if path:
            self.SetCustomImage(path)

    def ShowCustomImage(self, image):
        """Show the chosen image, or a blank one.

        The label must always have a live image: with image=None, CustomTkinter
        keeps pointing at the deleted one and the next change crashes.
        """
        if image is None:
            image = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
        new_image = ctk.CTkImage(light_image=image, dark_image=image, size=image.size)
        self.custom_preview.configure(image=new_image)
        self.custom_image = new_image

    def SetCustomImage(self, path):
        error = self.CheckCustomImage(path)
        self.ShowFormMessage(error or "")
        if error:
            return
        self.custom_path = path
        width, height = CONFIG["ribbon_size"]
        size = (width * 14, height * 14)
        image = LoadRgba(path, size)
        self.ShowCustomImage(image)
        if not self.custom_name.get().strip():
            guess = os.path.splitext(os.path.basename(path))[0]
            self.custom_name.insert(0, re.sub(r"[_\-]+", " ", guess).strip().title())
        self.custom_name.focus_set()

    def SubmitCustomRibbon(self):
        name = self.custom_name.get().strip()
        error = None
        if not self.custom_path:
            error = "Choose a PNG."
        elif not name:
            error = "Enter a name."
        elif name in RIBBON_FILES or name in self.custom_ribbons:
            error = "Name already used."
        elif re.search(r"[,;\n]", name):
            error = "Name cannot contain commas or semicolons."
        elif ParseRibbonList(WithCount(name, 1), [*self.custom_order, name])[0] != {name: 1}:
            error = "That name will not work in the list. Try another."
        else:
            error = self.CheckCustomImage(self.custom_path)
        if error is None:
            error = self.ImportCustomRibbon(name, self.custom_path, self.custom_device.get())
        self.ShowFormMessage(error or "")
        if error:
            return
        self.custom_path = ""
        self.custom_name.delete(0, "end")
        self.custom_device.set("None")
        self.ShowCustomImage(None)
        self.ClearSearch()
        self.ShowLeftView("RIBBONS")
        self.ribbon_list.FocusRow(name)

    def ImportCustomRibbon(self, name, path, device_type="None"):
        """Add a checked ribbon image. Returns an error message, or None."""
        device_count = 1
        directory = CustomRibbonDataDir()
        filename_base = SafeFilename(name, "custom_ribbon")
        filename = f"{filename_base}.png"
        counter = 2
        reserved = {
            entry["filename"].lower() for entry in self.missing_custom_entries
            if entry["name"] != name
        }
        while filename in reserved or os.path.exists(os.path.join(directory, filename)):
            filename = f"{filename_base}_{counter}.png"
            counter += 1
        destination = os.path.join(directory, filename)
        try:
            os.makedirs(directory, exist_ok=True)
            shutil.copyfile(path, destination)
            self.custom_ribbons[name] = destination
            self.custom_order.append(name)
            self.ribbon_vars[name] = ctk.BooleanVar(value=False)
            self.custom_vars[name] = self.ribbon_vars[name]
            if device_type != "None":
                folder, maximum = CUSTOM_DEVICE_TYPES[device_type]
                device_count = max(1, min(device_count, maximum))
                self.custom_device_config[name] = (folder, maximum)
                self.custom_device_vars[name] = ctk.StringVar(value=f"x{device_count}")
            else:
                self.custom_device_config.pop(name, None)
                self.custom_device_vars[name] = ctk.StringVar(value="x1")
            self.custom_positions[name] = len(self.ribbon_order)
            self.ribbon_order.append(name)
            self.SaveCustomRibbons()
        except (OSError, shutil.Error, ValueError):
            self.custom_ribbons.pop(name, None)
            self.custom_order = [item for item in self.custom_order if item != name]
            self.ribbon_vars.pop(name, None)
            self.custom_vars.pop(name, None)
            self.custom_positions.pop(name, None)
            self.custom_device_config.pop(name, None)
            self.custom_device_vars.pop(name, None)
            if name in self.ribbon_order:
                self.ribbon_order.remove(name)
            try:
                if os.path.isfile(destination):
                    os.remove(destination)
            except OSError:
                pass
            return "Could not save ribbon."

        self.missing_custom_entries = [
            entry for entry in self.missing_custom_entries if entry["name"] != name
        ]
        self.rendered_ribbon_cache.clear()
        self.ribbon_list.ForgetImages()
        self.ApplyRibbonList()
        self.ribbon_vars[name].set(True)
        self.RedrawPreview()
        self.ShowStatus(f"Added {name}")
        return None

    def DeleteCustomRibbon(self, name):
        path = self.custom_ribbons.pop(name, None)
        custom_order_snapshot = list(self.custom_order)
        ribbon_order_snapshot = list(getattr(self, "ribbon_order", []))
        custom_var = self.custom_vars.pop(name, None)
        ribbon_var = self.ribbon_vars.pop(name, None)
        custom_position = self.custom_positions.pop(name, None)
        custom_device_config = self.custom_device_config.pop(name, None)
        custom_device_var = self.custom_device_vars.pop(name, None)
        if name in self.custom_order:
            self.custom_order.remove(name)
        if name in self.ribbon_order:
            self.ribbon_order.remove(name)
        self.base_ribbon_cache.pop(name, None)
        try:
            self.SaveCustomRibbons()
        except (OSError, ValueError):
            self.custom_ribbons[name] = path
            self.custom_order[:] = custom_order_snapshot
            self.ribbon_order[:] = ribbon_order_snapshot
            if custom_var is not None:
                self.custom_vars[name] = custom_var
            if ribbon_var is not None:
                self.ribbon_vars[name] = ribbon_var
            if custom_position is not None:
                self.custom_positions[name] = custom_position
            if custom_device_config is not None:
                self.custom_device_config[name] = custom_device_config
            if custom_device_var is not None:
                self.custom_device_vars[name] = custom_device_var
            self.ShowStatus("Could not delete ribbon.", error=True)
            return
        if path:
            try:
                os.chmod(path, stat.S_IWRITE)
                os.remove(path)
            except OSError:
                pass
        self.RemoveFromHistory(name)
        self.rendered_ribbon_cache.clear()
        self.preview_signature = None
        self.ribbon_list.ForgetImages()
        self.ribbon_list.Redraw()
        self.RedrawPreview()
        self.ShowStatus(f"Deleted custom ribbon: {name}")

    def MoveCustomToPosition(self, name, position):
        if name not in self.ribbon_order:
            return
        position = max(0, min(position, len(self.ribbon_order) - 1))
        current_index = self.ribbon_order.index(name)
        if position == current_index:
            return
        self.ribbon_order.pop(current_index)
        self.ribbon_order.insert(position, name)
        self.custom_positions[name] = position
        self.ribbon_list.Redraw()
        try:
            self.SaveCustomRibbons()
        except (OSError, ValueError):
            self.ShowStatus("Could not save position.", error=True)
        self.RedrawPreview()

    def PrecedenceKey(self, name):
        base_name = BaseRibbonName(name)
        return ORDER_OF_PRECEDENCE.get(base_name, len(RIBBON_NAMES) + 1)

    def ActiveRibbons(self):
        selected = []
        for name in self.ribbon_order:
            if self.ribbon_vars[name].get():
                selected.append(self.lom_variant.get() if name == "Legion of Merit" else name)
        return selected

    @staticmethod
    def ImageSize():
        return CONFIG["ribbon_size"]

    def RibbonImage(self, name):
        cache = self.base_ribbon_cache
        if name in cache:
            return cache[name].copy()

        filename = RIBBON_FILES.get(name)
        size = self.ImageSize()
        if name in self.custom_ribbons:
            path = self.custom_ribbons[name]
            if os.path.isfile(path):
                try:
                    image = LoadRgba(path, size)
                except (OSError, ValueError):
                    image = Image.new("RGBA", size, (110, 110, 110, 255))
            else:
                image = Image.new("RGBA", size, (110, 110, 110, 255))
            cache[name] = image
            return image.copy()
        if not filename:
            image = Image.new("RGBA", size, (0, 0, 0, 0))
        else:
            path = ResourcePath(os.path.join("Ribbons", filename))
            if os.path.isfile(path):
                try:
                    image = LoadRgba(path, size)
                except (OSError, ValueError):
                    image = Image.new("RGBA", size, (110, 110, 110, 255))
            else:
                image = Image.new("RGBA", size, (110, 110, 110, 255))
        cache[name] = image
        return image.copy()

    def DeviceImage(self, folder, count):
        key = (folder, count)
        if key in self.device_cache:
            return self.device_cache[key].copy()
        size = self.ImageSize()
        path = ResourcePath(os.path.join("Devices", folder, f"{count}.png"))
        if not os.path.isfile(path):
            return None
        try:
            image = LoadRgba(path, size)
        except (OSError, ValueError):
            return None
        self.device_cache[key] = image
        return image.copy()

    def WithDevice(self, image, ribbon_name):
        lookup = BaseRibbonName(ribbon_name)
        config = DEVICE_CONFIG.get(lookup)
        if lookup in self.custom_ribbons:
            config = self.custom_device_config.get(lookup)
        if not config:
            return image
        count = (
            self.custom_device_vars[lookup].get()
            if lookup in self.custom_ribbons
            else self.device_vars[lookup].get()
        )
        if count == "x1":
            return image
        cache_key = (ribbon_name, lookup, count)
        if cache_key in self.rendered_ribbon_cache:
            return self.rendered_ribbon_cache[cache_key].copy()
        overlay = self.DeviceImage(config[0], count)
        if overlay is None:
            self.ShowStatus("Device image missing.", error=True)
            return image
        image.alpha_composite(overlay)
        self.rendered_ribbon_cache[cache_key] = image
        return image

    @staticmethod
    def MakeRows(ribbons, offset=False):
        per_row = CONFIG["ribbons_per_row"]
        if offset and len(ribbons) >= per_row * 2 and len(ribbons) % per_row == 0:
            rows = [ribbons[:1], ribbons[1:per_row]]
            rows.extend(
                ribbons[i:i + per_row]
                for i in range(per_row, len(ribbons), per_row)
            )
            return rows
        if (
            offset
            and len(ribbons) >= per_row * 2 + 1
            and len(ribbons) % per_row == 1
        ):
            rows = [ribbons[:2], ribbons[2:4]]
            rows.extend(
                ribbons[i:i + per_row]
                for i in range(4, len(ribbons), per_row)
            )
            return rows

        top_row_size = len(ribbons) % per_row
        rows = [ribbons[:top_row_size]] if top_row_size else []
        rows.extend(
            ribbons[i:i + per_row]
            for i in range(top_row_size, len(ribbons), per_row)
        )
        return rows

    @staticmethod
    def CenteredXOffset(container_width, row_width):
        return (container_width - row_width + 1) // 2

    @staticmethod
    def OffsetLayoutEnabled(ribbon_count, offset):
        return offset and ribbon_count >= CONFIG["ribbons_per_row"]

    def RackPlacements(self, ribbons, offset=False):
        rows = self.MakeRows(ribbons, offset=offset)
        ribbon_width, ribbon_height = self.ImageSize()
        rack_width = CONFIG["ribbons_per_row"] * ribbon_width
        placements = []
        for row_index, row in enumerate(rows):
            row_width = len(row) * ribbon_width
            left = (
                rack_width - row_width
                if offset else self.CenteredXOffset(rack_width, row_width)
            )
            for col_index, name in enumerate(row):
                placements.append((name, left + col_index * ribbon_width, row_index * ribbon_height))
        return placements, rack_width, len(rows) * ribbon_height

    def BuildRackImage(self, ribbons=None):
        ribbons = self.ActiveRibbons() if ribbons is None else ribbons
        if not ribbons:
            return None
        offset = self.OffsetLayoutEnabled(len(ribbons), self.offset_var.get())
        ribbon_width, ribbon_height = self.ImageSize()
        placements, rack_width, rack_height = self.RackPlacements(ribbons, offset=offset)
        rack = Image.new(
            "RGBA",
            (rack_width, rack_height),
            (0, 0, 0, 0)
        )
        for name, x, y in placements:
            ribbon = self.WithDevice(self.RibbonImage(name), name)
            rack.alpha_composite(ribbon, (x, y))
        return rack

    def SchedulePreview(self):
        if self.preview_after_id is not None:
            self.root.after_cancel(self.preview_after_id)
        self.preview_after_id = self.root.after(40, self.DrawPreview)

    def RedrawPreview(self):
        """Bring everything on screen in line with the current selection."""
        if not hasattr(self, "status_label"):
            return
        self.SyncRibbonList()
        self.SyncPresets()
        self.RecordHistory()
        self.ribbon_list.ScheduleRedraw()
        self.UpdateHeading()
        self.DrawPreview()

    def UpdateHeading(self):
        name = self.preview_hover
        if self.uniform_var.get():
            text = name.capitalize() if name else UNIFORM_RANKS[self.uniform_rank][1]
        elif name is None:
            count = len(self.ActiveRibbons())
            text = "1 ribbon" if count == 1 else f"{count} ribbons"
        else:
            count = self.DeviceCount(name)
            text = f"{name} x{count}" if count > 1 else name
        if self.selection_label.cget("text") != text:
            self.selection_label.configure(text=text)

    def DrawPreview(self):
        if self.preview_after_id is not None:
            self.root.after_cancel(self.preview_after_id)
            self.preview_after_id = None
        canvas = self.preview_canvas
        ribbons = self.ActiveRibbons()
        width, height = canvas.winfo_width(), canvas.winfo_height()
        uniform = None
        if self.uniform_var.get():
            uniform = (
                self.uniform_gender, self.uniform_rank, self.nametape_text.get()
            )
        signature = (
            tuple(self.CurrentSelection().items()), self.offset_var.get(), width, height, uniform
        )
        if signature == self.preview_signature:
            return
        self.preview_signature = signature
        self.preview_zones = []
        self.SetPreviewHover(None)
        canvas.delete("all")
        if uniform:
            self.DrawUniform(width, height)
            return
        if not ribbons:
            return
        rack = self.BuildRackImage(ribbons)
        zoom = round(PREVIEW_ZOOM * self.ribbon_list.frame._get_widget_scaling())
        zoom = max(1, min(zoom, width // rack.width, height // rack.height))
        self.preview_photo = ImageTk.PhotoImage(
            rack.resize((rack.width * zoom, rack.height * zoom), Image.Resampling.NEAREST)
        )
        left = (width - rack.width * zoom) // 2
        top = (height - rack.height * zoom) // 2
        canvas.create_image(left, top, anchor="nw", image=self.preview_photo)
        offset = self.OffsetLayoutEnabled(len(ribbons), self.offset_var.get())
        placements, _, _ = self.RackPlacements(ribbons, offset=offset)
        ribbon_width, ribbon_height = self.ImageSize()
        self.preview_zones = [
            (
                left + x * zoom, top + y * zoom,
                left + (x + ribbon_width) * zoom, top + (y + ribbon_height) * zoom, name
            )
            for name, x, y in placements
        ]

    def PreviewRibbonAt(self, event):
        for x1, y1, x2, y2, name in self.preview_zones:
            if x1 <= event.x < x2 and y1 <= event.y < y2:
                return x1, y1, x2, y2, name
        return None

    def OnPreviewMotion(self, event):
        self.SetPreviewHover(self.PreviewRibbonAt(event))

    def SetPreviewHover(self, zone):
        name = zone[4] if zone else None
        if name == self.preview_hover:
            return
        self.preview_hover = name
        self.preview_canvas.delete("hover")
        if zone:
            self.preview_canvas.create_rectangle(
                *zone[:4], outline=THEME["highlight"], width=2, tags="hover"
            )
        self.preview_canvas.configure(cursor="hand2" if zone else "")
        self.UpdateHeading()

    def OnPreviewClick(self, event):
        """Jump to the clicked ribbon in the list."""
        zone = self.PreviewRibbonAt(event)
        if zone and self.uniform_var.get():
            self.ShowLeftView(zone[4])
        elif zone:
            self.ClearSearch()
            self.ShowLeftView("RIBBONS")
            self.root.update_idletasks()
            self.ribbon_list.FocusRow(BaseRibbonName(zone[4]))

    def SyncPresets(self):
        for name, ribbon_list in PRESETS.items():
            active = all(self.ribbon_vars[ribbon].get() for ribbon in ribbon_list)
            if self.preset_vars[name].get() != active:
                self.preset_vars[name].set(active)

    def SelectAll(self):
        for var in self.ribbon_vars.values():
            var.set(True)
        self.RedrawPreview()

    def DeselectAll(self):
        self.ClearRibbonList()
        for var in self.ribbon_vars.values():
            var.set(False)
        self.RedrawPreview()

    def ChangeCustomDeviceCount(self):
        self.rendered_ribbon_cache.clear()
        self.preview_signature = None
        self.RedrawPreview()
        try:
            self.SaveCustomRibbons()
        except (OSError, ValueError):
            self.ShowStatus("Could not save count.", error=True)
            return

    def ResetDevices(self):
        for var in self.device_vars.values():
            var.set("x1")
        for var in self.custom_device_vars.values():
            var.set("x1")
        self.lom_variant.set("Legion of Merit")
        self.rendered_ribbon_cache.clear()
        self.preview_signature = None
        self.RedrawPreview()
        try:
            self.SaveCustomRibbons()
        except (OSError, ValueError):
            self.ShowStatus("Could not save reset counts.", error=True)
            return
        self.ShowStatus("All counts and variants reset.")

    def TogglePreset(self, preset_name):
        selected = self.preset_vars[preset_name].get()
        for ribbon in PRESETS[preset_name]:
            self.ribbon_vars[ribbon].set(selected)
        self.RedrawPreview()

    def DefaultFilename(self):
        kind = "Uniform" if self.uniform_var.get() else "RibbonRack"
        return f"{SafeFilename(self.filename_entry.get(), 'Default')}_{kind}"

    def SaveRack(self):
        """Save straight to the save folder, never overwriting an older rack."""
        base = os.path.join(self.save_folder, self.DefaultFilename())
        path = f"{base}.png"
        counter = 2
        while os.path.exists(path):
            path = f"{base}_{counter}.png"
            counter += 1
        self.WriteRack(path)

    def SaveRackAs(self):
        image, message = self.ExportImage()
        if image is None:
            self.ShowStatus(message, error=True)
            return
        path = filedialog.asksaveasfilename(
            title="Save Uniform" if self.uniform_var.get() else "Save Ribbon Rack",
            parent=self.root, initialdir=self.save_folder,
            initialfile=f"{self.DefaultFilename()}.png", defaultextension=".png",
            filetypes=[("PNG image", "*.png")]
        )
        if path and self.WriteRack(path):
            self.save_folder = os.path.dirname(os.path.abspath(path))

    def WriteRack(self, path):
        image, message = self.ExportImage()
        if image is None:
            self.ShowStatus(message, error=True)
            return False
        try:
            image.save(path)
        except (OSError, ValueError):
            self.ShowStatus("Save failed.", error=True)
            return False
        self.saved_path = os.path.abspath(path)
        folder = os.path.basename(os.path.dirname(self.saved_path))
        self.ShowStatus(f"Saved {os.path.basename(path)} to {folder}.{message}" if message else f"Saved {os.path.basename(path)} to {folder}", saved=True)
        return True

    def ShowSavedFile(self):
        if self.saved_path and os.path.isfile(self.saved_path) and sys.platform == "win32":
            subprocess.Popen(f'explorer /select,"{os.path.normpath(self.saved_path)}"')

    def CopyRack(self):
        image, message = self.ExportImage()
        if image is None:
            self.ShowStatus(message, error=True)
            return
        try:
            self.CopyImageToClipboard(image)
            self.ShowStatus(f"Copied. Paste it anywhere with Ctrl+V.{message}")
        except (OSError, RuntimeError):
            self.ShowStatus("Copy failed.", error=True)

    def CopyImageToClipboard(self, image):
        if os.name != "nt":
            raise RuntimeError("Image clipboard copying is only supported on Windows.")

        dib = self.DibV5Data(image)
        user32 = ctypes.WinDLL("user32", use_last_error=True)
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        user32.OpenClipboard.argtypes = [wintypes.HWND]
        user32.OpenClipboard.restype = wintypes.BOOL
        user32.EmptyClipboard.restype = wintypes.BOOL
        user32.SetClipboardData.argtypes = [wintypes.UINT, ctypes.c_void_p]
        user32.SetClipboardData.restype = ctypes.c_void_p
        user32.CloseClipboard.restype = wintypes.BOOL
        kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
        kernel32.GlobalAlloc.restype = ctypes.c_void_p
        kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
        kernel32.GlobalLock.restype = ctypes.c_void_p
        kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
        kernel32.GlobalUnlock.restype = wintypes.BOOL
        kernel32.GlobalFree.argtypes = [ctypes.c_void_p]
        kernel32.GlobalFree.restype = ctypes.c_void_p

        memory = kernel32.GlobalAlloc(0x0002, len(dib))
        if not memory:
            raise ctypes.WinError(ctypes.get_last_error())
        locked = kernel32.GlobalLock(memory)
        if not locked:
            error = ctypes.get_last_error()
            kernel32.GlobalFree(memory)
            raise ctypes.WinError(error)
        ctypes.memmove(locked, dib, len(dib))
        kernel32.GlobalUnlock(memory)

        if not user32.OpenClipboard(self.root.winfo_id()):
            error = ctypes.get_last_error()
            kernel32.GlobalFree(memory)
            raise ctypes.WinError(error)
        try:
            if not user32.EmptyClipboard():
                raise ctypes.WinError(ctypes.get_last_error())
            if not user32.SetClipboardData(17, memory):
                raise ctypes.WinError(ctypes.get_last_error())
            memory = None
        finally:
            user32.CloseClipboard()
            if memory:
                kernel32.GlobalFree(memory)

    @staticmethod
    def DibV5Data(image):
        width, height = image.size
        pixels = image.convert("RGBA").tobytes("raw", "BGRA")
        header = struct.pack(
            "<IiiHHIIiiII",
            124, width, -height, 1, 32, 3, len(pixels), 0, 0, 0, 0
        )
        masks = struct.pack("<IIII", 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000)
        return header + masks + struct.pack("<I", 0x73524742) + bytes(64) + pixels

    def ShowStatus(self, message, error=False, saved=False):
        if self.status_after_id is not None:
            self.root.after_cancel(self.status_after_id)
        self.status_label.configure(
            text=message, text_color=THEME["danger"] if error else THEME["good"]
        )
        if saved:
            self.folder_button.grid(row=0, column=1, padx=(8, 0))
        else:
            self.folder_button.grid_remove()
        self.status_after_id = self.root.after(12000 if saved else 5000, self.ClearStatus)

    def ClearStatus(self):
        self.status_after_id = None
        self.folder_button.grid_remove()
        self.status_label.configure(text="")

    def Run(self):
        self.root.mainloop()


if __name__ == "__main__":
    RibbonRackBuilder().Run()
