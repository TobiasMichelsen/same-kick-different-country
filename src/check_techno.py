import re

RENAMED = {
    "Korea, South": "South Korea",
    "Korea, North": "North Korea",
    "Moldova": "Moldova, Republic of",
}

SINGLE_NAMES = {
    "Antigua & Barbuda", "Bahamas, The", "Bosnia & Herzegovina",
    "Congo, Democratic Republic of the", "Congo, Republic of the",
    "French Southern & Antarctic Lands", "Gambia, The", "Man, Isle of",
    "Micronesia, Federated States of", "Moldova, Republic of", "Trinidad & Tobago",
}

REGIONS = {
    "Africa", "Asia", "Australasia", "Benelux", "Central America", "Europe",
    "Gulf Cooperation Council", "Middle East", "North America (inc Mexico)",
    "Scandinavia", "South America", "South East Asia", "South Pacific", "Worldwide",
}

FORMER_STATES = {
    "Belgian Congo", "Czech And Slovak Federative Republic", "Czechoslovakia",
    "Dutch East Indies", "German Democratic Republic (GDR)", "Korea (pre-1945)",
    "Netherlands Antilles", "Rhodesia", "Serbia and Montenegro", "South Vietnam",
    "South West Africa", "Southern Rhodesia", "Southern Sudan", "USSR",
    "Upper Volta", "Yugoslavia", "Zaire",
}

AMBIGUOUS = {"Korea"}

JUNK = {"", "?", "==========", "==========="}


def normalize_country(name):
    name = name.replace("&amp;", "&").replace("  ", " & ").strip()
    return RENAMED.get(name, name)


def country_kind(name):
    if name in JUNK or name in AMBIGUOUS:
        return "missing"
    if name in REGIONS:
        return "region"
    if name in FORMER_STATES:
        return "former_state"
    if name in SINGLE_NAMES:
        return "country"
    if "&" in name or "," in name:
        return "multi"
    return "country"


def parse_year(value):
    s = value.strip()
    if re.fullmatch(r"\d{4}", s) and 1850 <= int(s) <= 2026:
        return int(s)
    return None