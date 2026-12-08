"""Names of random-suffix variants ("of the Bear"), keyed by Blizzard bonus id.

The auction API identifies a "Feral Cloak of the Bear" only as item 15309 with bonus
list [12722]. Each id below was resolved through Wowhead Forever's tooltips on three
different items and named the same suffix every time (checked 2026-12-08), so one id
means one suffix whatever the item. The reverse does not hold: some item lines carry
their own ids for a suffix ("of the Sorcerer" is 12745 on most gear but 12905/12906
on some weapons), which is why the table is keyed by id.

An id missing from the table keeps the old "[variant 12345]" label until it is added.
"""

from __future__ import annotations

SUFFIXES: dict[int, str] = {
    12688: "of Intellect", 12689: "of Spirit", 12690: "of Stamina",
    12691: "of the Owl",
    12718: "of the Eagle", 12719: "of the Whale", 12720: "of the Owl",
    12721: "of the Monkey", 12722: "of the Bear", 12723: "of the Gorilla",
    12724: "of the Falcon", 12725: "of the Boar", 12726: "of the Wolf",
    12727: "of the Tiger", 12728: "of Agility", 12729: "of Intellect",
    12730: "of Spirit", 12731: "of Stamina", 12732: "of Strength",
    12733: "of Power", 12734: "of Magic", 12735: "of Healing",
    12736: "of Defense", 12737: "of Regeneration", 12738: "of Concentration",
    12739: "of Eluding", 12740: "of Arcane Protection", 12741: "of Fire Protection",
    12742: "of Frost Protection", 12743: "of Nature Protection", 12744: "of Shadow Protection",
    12745: "of the Sorcerer", 12746: "of the Elder", 12747: "of the Channeler",
    12748: "of the Physician", 12749: "of the Prophet", 12750: "of the Hierophant",
    12751: "of the Bandit", 12752: "of the Beast", 12753: "of the Champion",
    12754: "of the Defender", 12755: "of the Knight", 12756: "of Arcane Wrath",
    12757: "of Fiery Wrath", 12758: "of Frozen Wrath", 12759: "of Holy Wrath",
    12760: "of Nature's Wrath", 12761: "of Shadow Wrath",
    12905: "of the Sorcerer", 12906: "of the Sorcerer", 12907: "of the Elder",
    12908: "of the Elder", 12909: "of the Channeler", 12910: "of the Channeler",
    12911: "of the Physician", 12912: "of the Physician", 12913: "of the Prophet",
    12914: "of the Prophet", 12915: "of the Hierophant", 12916: "of the Hierophant",
    12917: "of Magic", 12918: "of Magic", 12919: "of Healing",
    12920: "of Healing",
    13002: "of Arcane Resistance", 13003: "of Frost Resistance", 13004: "of Nature Resistance",
    13005: "of Shadow Resistance", 13006: "of Fire Resistance",
    13012: "of the Eagle", 13013: "of the Whale", 13014: "of the Monkey",
    13015: "of the Bear", 13016: "of the Boar",
    13018: "of the Tiger", 13019: "of Agility", 13020: "of Stamina",
    13021: "of Strength", 13022: "of Power", 13023: "of the Beast",
    13024: "of the Bandit", 13025: "of Holy Wrath",
    13027: "of the Defender",
    13055: "of Magic", 13056: "of Healing", 13057: "of Arcane Wrath",
    13058: "of Fiery Wrath", 13059: "of Frozen Wrath", 13060: "of Holy Wrath",
    13061: "of Nature's Wrath", 13062: "of Shadow Wrath", 13063: "of Regeneration",
    13064: "of Concentration",
    13090: "of Spirit",
    13092: "of the Sorcerer", 13093: "of the Elder", 13094: "of the Channeler",
    13097: "of the Hierophant",
    13103: "of Defense",
    13179: "of Frost Protection", 13180: "of Nature Protection", 13181: "of Shadow Protection",
}


def suffix_name(bonus: str | None) -> str:
    """'12741' -> 'of Fire Protection'; '' -> ''; an unknown id -> '[variant 12741]'.

    bonus is the variant's bonus list as stored: ids joined by ':'.
    """
    if not bonus:
        return ""
    for part in bonus.split(":"):
        if part.isdigit() and int(part) in SUFFIXES:
            return SUFFIXES[int(part)]
    return f"[variant {bonus}]"
