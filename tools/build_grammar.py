#!/usr/bin/env python3
"""
Erzeugt syntaxes/dmis.tmLanguage.json aus den Wortlisten unten.

Wortlisten pflegen -> Skript ausführen:
    python tools/build_grammar.py

Quelle der Wortlisten: Werth "Anwenderhandbuch DMIS Programmierung" (A 757d),
Kapitel 2 (Konventionen), 3 (Syntax) und 5 (Referenz).
"""
import json
import pathlib

# ---------------------------------------------------------------------------
# Hauptbefehle (stehen vor dem "/")
# ---------------------------------------------------------------------------
CONTROL_FLOW = ["IF", "JUMPTO", "CALL", "ONERROR", "ONCANCEL", "LOOP"]
STRUCTURE = ["BEGIN", "END", "MACRO", "INCLUDE", "INSERT"]
ASSIGN = ["LET"]
DECLARE = ["DECL"]
DEFINITIONS = ["FEAT", "TOL", "WINDEF", "ALGDEF", "LITDEF", "FILDEF",
               "SNSDEF", "TRANS", "ROTATE", "DATSET", "DATDEF"]
MEASUREMENT = ["GOTO", "GOTAB", "ROTAB", "ROTSET", "MOVETO", "MODE", "MEAS",
               "PTMEAS", "SNSLCT", "SNSET", "CONST", "SAVE", "RECALL",
               "MIRROR", "WKPLAN", "WKLPAN", "OUTPUT"]
IO_SYSTEM = ["FILE", "SYSTEM", "PROTOCOL", "CAD", "IMAGE", "GRAPHIC", "MENU",
             "TEXT", "DIALOG"]

# Befehle ohne "/"
STANDALONE_STRUCTURE = ["ENDMAC", "ENDFIL"]
STANDALONE_MEAS = ["ENDMES"]
IF_WORDS = ["THEN", "ELSE"]

# Dialog-Steuerelemente (im Handbuch auch in gemischter Schreibweise)
DIALOG_CONTROLS = ["PUSHBUTTON", "OKBUTTON", "CANCELBUTTON", "TEXTBOX",
                   "TEXT", "OPTIONGROUP", "OPTIONBUTTON", "CHECKBOX",
                   "LISTBOX", "COMBOBOX", "DROPDOWNTEXT", "COLORBOX",
                   "BITMAP", "HSLIDER", "VSLIDER", "GROUPBOX", "FILESELECT"]

# ---------------------------------------------------------------------------
# Elementtypen und Toleranzarten
# ---------------------------------------------------------------------------
FEATURE_TYPES = ["POINT", "LINE", "CIRCLE", "PLANE", "SPHERE", "CONE",
                 "CYLNDR", "INVOLUTE", "FLAECHE", "DIST", "ANGLE", "TORUS",
                 "ELLIPS", "LENGTH"]
TOLERANCE_TYPES = ["DISTB", "ANGLT", "ANGLM", "ANGLB", "ANGL", "LOCTOL",
                   "AREA", "VALUE", "STRGHT", "CIRCLTY", "FLAT", "CYLCTY",
                   "EVTOL", "POINTX", "POINTY", "POINTZ", "VECTORPHI",
                   "VECTORTHETA", "DIAM", "FTOL", "LTPOS", "DST", "RAD"]

# ---------------------------------------------------------------------------
# Nebenwörter / Parameter (nach dem "/")
# ---------------------------------------------------------------------------
PARAMETERS = [
    # Blöcke
    "CHFILE", "DIALOGPARAMETER", "DIALOG",
    # Datei
    "OPEN", "APPEND", "CLOSE", "DELETE", "OPENREAD", "INPUT",
    # SYSTEM
    "WAIT", "EXECUTE", "ERROR", "TRANSPARENT", "BV", "MC", "RT", "BL",
    "MA_DEV", "TT_DEV", "WFPCALI", "JOYSPEED", "MEASSPEED", "SPEED",
    "REINIT", "HARDWARE", "SLIDER1", "SLIDER2", "SLIDER3", "OPTION1",
    "OPTION2", "OPTION3", "SELECTION1", "SELECTION2", "SELECTION3",
    "POSITION", "SYNC", "ON", "OFF", "AUTO", "MODUS", "SYNCHRON",
    "ASYNCHRON", "EXIT", "SOUND", "IMPORT",
    # SNSET
    "SCAN_DEV", "SCAN_DIST", "WINDOW", "SEARCH", "APPRCH",
    # ONERROR
    "MANUAL",
    # PROTOCOL / CAD / IMAGE / GRAPHIC
    "PRINTER", "FORMFEED", "SCREEN", "SPC", "HEADER", "PRINT", "CLEAR",
    "EXPORT", "POL", "POLNEG", "VIEWPORT", "LOAD", "RGSTUPDATE",
    # TEXT
    "QUERY", "DECISION", "SYSOP", "INI", "READ", "OUTPUT",
    # INSERT
    "BEFORE", "HERE",
    # Drehachse
    "ROTTOT", "ROTOT", "ROTNUL", "ABSL", "SHORT", "MNDST", "ROTAXIS",
    # Ausrichtung
    "XORIG", "YORIG", "ZORIG", "XAXIS", "YAXIS", "ZAXIS", "XY", "YZ", "ZX",
    "NONE", "XYPLAN", "ZXPLAN", "YZPLAN", "PT2PT", "NOMINL",
    # MODE / Messung
    "PROG", "MAN", "COUNT", "THRU", "BF", "INTOF", "MIDLI",
    # Elementdefinition
    "CART", "UNBND", "INNER", "OUTER", "BOX", "CODE",
    # Licht
    "OBLQ", "BACK", "SURF",
    # Sensoren
    "VIDEO", "PROBE", "FIXED",
    # Datentypen (DECL)
    "INT", "CHAR", "REAL", "LONG", "GLOBAL", "LOCAL",
    # Farben (COLORBOX)
    "BLACK", "BLUE", "GREEN", "CYAN", "RED", "MAGENTA", "BROWN", "GRAY",
    "WHITE", "YELLOW",
]
DIRECTIONS = ["XDIR", "YDIR", "ZDIR"]

# ---------------------------------------------------------------------------
# Funktionen
# ---------------------------------------------------------------------------
MATH_FUNCTIONS = ["SQRT", "SQR", "EXP", "LN", "ABS", "ASIN", "ACOS", "ATAN",
                  "SIN", "COS", "TAN", "COT", "SGN", "GZ", "RND", "RAD",
                  "DEG", "FLOOR", "CEIL"]
STRING_FUNCTIONS = ["STRCMP", "STRFCT", "STRLEN", "FILEEXIST", "FILESELECT",
                    "WRITEARRAY", "READARRAY"]

# ---------------------------------------------------------------------------
# Systemvariablen ($...)
# ---------------------------------------------------------------------------
SYSTEM_VARIABLES = [
    "ERRORCODE", "ERRORLINE", "CALLARG", "DATE", "DATEDAY", "DATEMONTH",
    "DATEYEAR", "TIME", "TIMESEC", "TIMEMIN", "TIMEHOUR", "SENSOR",
    "SNSINDEX", "USERACTIV", "USERLEVEL", "USERNAME", "PRINTERACTIVE",
    "FILEACTIVE", "SPCACTIVE", "SPCACTVIE", "LOOPCOUNT", "UPPREFIX",
    "SYSEMPTYSTRING", "SYSTEACHINACTIVE", "SYSAUTOACTIVE", "SYSASACTIVE",
    "SYSDMISFILENAME", "SYSDMISAUTONAME", "SYSDMISMACRONAME", "SYSNOGOTO",
    "GETUPPREFIX", "TOLSTATE", "TOLLIMIT", "SHOWMACRODIALOG",
]

# ---------------------------------------------------------------------------
# Elementzugriff &Element|ATTR
# ---------------------------------------------------------------------------
ELEMENT_ATTRIBUTES = ["MCPOSX", "MCPOSY", "MCPOSZ", "POSW1", "POSW2",
                      "POSX", "POSY", "POSZ", "MCX", "MCY", "MCZ",
                      "FEATSTRAT", "PCOUNT", "TYPE", "WKL", "DST",
                      "DX", "DY", "DZ", "FT", "LT", "X", "Y", "Z", "A", "D"]

# Bezeichner-Präfixe X(name)
REF_PREFIXES = ["FA", "FC", "F", "T", "D", "S", "VW", "VA", "VL", "VF", "RT",
                "DAT"]

# Header-Felder des Werth-Kommentar-Headers (Kap. 2.6)
HEADER_FIELDS = ["Filename", "FileType", "Description", "Revision", "Date",
                 "Needed Files", "Programmed by", "Tel\\. Hotline"]

IDENT = r"[A-Za-z_][A-Za-z0-9_]*"


def alt(words):
    # längere Wörter zuerst, damit z.B. SQRT vor SQR greift
    return "|".join(sorted(set(words), key=lambda w: (-len(w), w)))


def head(words, scope):
    """Hauptbefehl, direkt gefolgt von '/'."""
    return {
        "match": rf"\b({alt(words)})\s*(/)",
        "captures": {
            "1": {"name": scope},
            "2": {"name": "punctuation.separator.command.dmis"},
        },
    }


grammar = {
    "$schema": "https://raw.githubusercontent.com/martinring/tmlanguage/master/tmlanguage.json",
    "name": "DMIS (WinWerth)",
    "scopeName": "source.dmis",
    "fileTypes": ["dms", "dmi"],
    "patterns": [
        {"include": "#comment"},
        {"include": "#string"},
        {"include": "#continuation"},
        {"include": "#label-definition"},
        {"include": "#declaration"},
        {"include": "#macro-definition"},
        {"include": "#dialog-name"},
        {"include": "#call"},
        {"include": "#definition"},
        {"include": "#reference"},
        {"include": "#element-access"},
        {"include": "#variable"},
        {"include": "#function"},
        {"include": "#command"},
        {"include": "#dialog-control"},
        {"include": "#label-reference"},
        {"include": "#constant"},
        {"include": "#number"},
        {"include": "#operator"},
        {"include": "#punctuation"},
    ],
    "repository": {
        # ---------------------------------------------------------------
        "comment": {
            "begin": r"\$\$",
            "beginCaptures": {"0": {"name": "punctuation.definition.comment.dmis"}},
            "end": r"$",
            "name": "comment.line.double-dollar.dmis",
            "patterns": [
                {
                    "match": rf"\G\s*({'|'.join(HEADER_FIELDS)})\s*(:)",
                    "captures": {
                        "1": {"name": "keyword.other.documentation.header.dmis"},
                        "2": {"name": "punctuation.separator.dmis"},
                    },
                },
                {
                    "match": r"\G\s*([*\-=]{5,})\s*$",
                    "name": "comment.line.separator.dmis",
                },
                {
                    "match": r"\b(TODO|FIXME|HACK|XXX|NOTE|ACHTUNG)\b",
                    "name": "keyword.other.todo.dmis",
                },
            ],
        },
        # ---------------------------------------------------------------
        "string": {
            "begin": "'",
            "beginCaptures": {"0": {"name": "punctuation.definition.string.begin.dmis"}},
            "end": "'|$",
            "endCaptures": {"0": {"name": "punctuation.definition.string.end.dmis"}},
            "name": "string.quoted.single.dmis",
            "patterns": [
                {
                    "match": rf"(\$)({alt(SYSTEM_VARIABLES)})\b(?:(:)(\d+))?",
                    "captures": {
                        "1": {"name": "punctuation.definition.variable.dmis"},
                        "2": {"name": "variable.language.system.dmis"},
                        "3": {"name": "punctuation.separator.format.dmis"},
                        "4": {"name": "constant.numeric.format.dmis"},
                    },
                    "name": "meta.interpolation.dmis",
                },
                {
                    # Variablen-Einbettung im Text, optional mit :Nachkommastellen
                    "match": rf"(\$)({IDENT})(?:(\[)([^\]]*)(\]))?(?:(:)(\d+))?",
                    "captures": {
                        "1": {"name": "punctuation.definition.variable.dmis"},
                        "2": {"name": "variable.other.interpolated.dmis"},
                        "3": {"name": "punctuation.section.brackets.dmis"},
                        "4": {"name": "variable.other.interpolated.dmis"},
                        "5": {"name": "punctuation.section.brackets.dmis"},
                        "6": {"name": "punctuation.separator.format.dmis"},
                        "7": {"name": "constant.numeric.format.dmis"},
                    },
                    "name": "meta.interpolation.dmis",
                },
                {
                    "match": r"\\(?:BL|CR)\b",
                    "name": "constant.character.escape.dmis",
                },
                {
                    # Kennzeichnung von Kommentarausgaben im Protokoll (Kap. 2.8)
                    "match": r"\G##",
                    "name": "markup.bold.marker.dmis",
                },
            ],
        },
        # ---------------------------------------------------------------
        "continuation": {
            "match": r"(?<!\$)\$\s*$",
            "name": "punctuation.separator.continuation.line.dmis",
        },
        # ---------------------------------------------------------------
        "label-definition": {
            "match": rf"^\s*(\()\s*({IDENT})\s*(\))\s*$",
            "captures": {
                "1": {"name": "punctuation.definition.label.begin.dmis"},
                "2": {"name": "entity.name.function.label.dmis"},
                "3": {"name": "punctuation.definition.label.end.dmis"},
            },
            "name": "meta.label.definition.dmis",
        },
        # ---------------------------------------------------------------
        "declaration": {
            "begin": r"\b(DECL)\s*(/)",
            "beginCaptures": {
                "1": {"name": "storage.type.declaration.dmis"},
                "2": {"name": "punctuation.separator.command.dmis"},
            },
            "end": r"(?=\$\$)|$",
            "name": "meta.declaration.dmis",
            "patterns": [
                {"include": "#continuation"},
                {
                    "match": r"\b(GLOBAL|LOCAL)\b",
                    "name": "storage.modifier.scope.dmis",
                },
                {
                    "match": r"\b(INT|CHAR|REAL|LONG)\b",
                    "name": "storage.type.primitive.dmis",
                },
                {"include": "#number"},
                {
                    "match": r"[\[\];]",
                    "name": "punctuation.section.brackets.dmis",
                },
                {"match": ",", "name": "punctuation.separator.comma.dmis"},
                {
                    "match": IDENT,
                    "name": "variable.other.declaration.dmis",
                },
            ],
        },
        # ---------------------------------------------------------------
        "macro-definition": {
            "begin": rf"\b(MACRO)\s*(/)\s*({IDENT})",
            "beginCaptures": {
                "1": {"name": "keyword.control.structure.dmis"},
                "2": {"name": "punctuation.separator.command.dmis"},
                "3": {"name": "entity.name.function.macro.dmis"},
            },
            "end": r"(?=\$\$)|$",
            "name": "meta.macro.definition.dmis",
            "patterns": [
                {"include": "#continuation"},
                {"match": ",", "name": "punctuation.separator.comma.dmis"},
                {"match": IDENT, "name": "variable.parameter.dmis"},
            ],
        },
        "dialog-name": {
            "patterns": [
                {
                    "match": rf"\b(BEGIN)\s*(/)\s*(DIALOG)\s*(,)\s*({IDENT})",
                    "captures": {
                        "1": {"name": "keyword.control.structure.dmis"},
                        "2": {"name": "punctuation.separator.command.dmis"},
                        "3": {"name": "support.constant.parameter.dmis"},
                        "4": {"name": "punctuation.separator.comma.dmis"},
                        "5": {"name": "entity.name.function.dialog.dmis"},
                    },
                },
                {
                    "match": rf"\b(DIALOG)\s*(/)\s*({IDENT})",
                    "captures": {
                        "1": {"name": "support.function.command.dmis"},
                        "2": {"name": "punctuation.separator.command.dmis"},
                        "3": {"name": "entity.name.function.dialog.dmis"},
                    },
                },
            ]
        },
        "call": {
            "match": rf"\b(CALL)\s*(/)\s*({IDENT})(?:\s*(\|)\s*({IDENT}))?",
            "captures": {
                "1": {"name": "keyword.control.flow.dmis"},
                "2": {"name": "punctuation.separator.command.dmis"},
                "3": {"name": "entity.name.function.macro.call.dmis"},
                "4": {"name": "punctuation.separator.prefix.dmis"},
                "5": {"name": "entity.name.namespace.prefix.dmis"},
            },
        },
        # ---------------------------------------------------------------
        "definition": {
            # F(name) = ...   T(tol) = ...   D(coord) = ...
            "match": rf"^\s*({alt(REF_PREFIXES)})\s*(\()\s*([^)]*?)\s*(\))\s*(=)",
            "captures": {
                "1": {"name": "storage.modifier.reference.dmis"},
                "2": {"name": "punctuation.section.parens.begin.dmis"},
                "3": {"patterns": [{"include": "#variable"},
                                   {"match": r"[^$\s]+",
                                    "name": "entity.name.type.definition.dmis"}]},
                "4": {"name": "punctuation.section.parens.end.dmis"},
                "5": {"name": "keyword.operator.assignment.dmis"},
            },
            "name": "meta.definition.dmis",
        },
        "reference": {
            "match": rf"\b({alt(REF_PREFIXES)})\s*(\()\s*([^)]*?)\s*(\))",
            "captures": {
                "1": {"name": "storage.modifier.reference.dmis"},
                "2": {"name": "punctuation.section.parens.begin.dmis"},
                "3": {"patterns": [{"include": "#variable"},
                                   {"match": r"[^$\s]+",
                                    "name": "entity.name.type.dmis"}]},
                "4": {"name": "punctuation.section.parens.end.dmis"},
            },
            "name": "meta.reference.dmis",
        },
        # ---------------------------------------------------------------
        "element-access": {
            "match": r"(&)([A-Za-z0-9_$äöüÄÖÜß]+)((?:\|[A-Za-z0-9_$]+)+)",
            "captures": {
                "1": {"name": "keyword.operator.element-access.dmis"},
                "2": {"patterns": [{"include": "#variable"},
                                   {"match": ".+", "name": "entity.name.type.dmis"}]},
                "3": {"patterns": [
                    {"match": r"\|", "name": "punctuation.accessor.dmis"},
                    {"match": rf"\b({alt(ELEMENT_ATTRIBUTES)})\b",
                     "name": "variable.other.property.dmis"},
                    {"include": "#variable"},
                    {"include": "#number"},
                ]},
            },
            "name": "meta.element-access.dmis",
        },
        # ---------------------------------------------------------------
        "variable": {
            "patterns": [
                {
                    "match": rf"(\$)({alt(SYSTEM_VARIABLES)})\b",
                    "captures": {
                        "1": {"name": "punctuation.definition.variable.dmis"},
                        "2": {"name": "variable.language.system.dmis"},
                    },
                },
                {
                    "match": rf"(\$)({IDENT})",
                    "captures": {
                        "1": {"name": "punctuation.definition.variable.dmis"},
                        "2": {"name": "variable.other.dmis"},
                    },
                },
            ]
        },
        # ---------------------------------------------------------------
        "function": {
            "patterns": [
                {
                    "match": rf"\b({alt(MATH_FUNCTIONS)})(?=\s*\()",
                    "name": "support.function.math.dmis",
                },
                {
                    "match": rf"\b({alt(STRING_FUNCTIONS)})(?=\s*\()",
                    "name": "support.function.string.dmis",
                },
            ]
        },
        # ---------------------------------------------------------------
        "command": {
            "patterns": [
                head(CONTROL_FLOW, "keyword.control.flow.dmis"),
                head(STRUCTURE, "keyword.control.structure.dmis"),
                head(ASSIGN, "keyword.other.let.dmis"),
                head(DEFINITIONS, "storage.type.definition.dmis"),
                head(MEASUREMENT, "keyword.other.measurement.dmis"),
                head(IO_SYSTEM, "support.function.command.dmis"),
                {"match": rf"\b({alt(STANDALONE_STRUCTURE)})\b",
                 "name": "keyword.control.structure.dmis"},
                {"match": rf"\b({alt(STANDALONE_MEAS)})\b",
                 "name": "keyword.other.measurement.dmis"},
                {"match": rf"\b({alt(IF_WORDS)})\b",
                 "name": "keyword.control.flow.dmis"},
            ]
        },
        "dialog-control": {
            # Steuerelemente stehen am Zeilenanfang, gefolgt von Komma/Zeilenende
            "match": rf"(?i)^\s*({alt(DIALOG_CONTROLS)})\b(?=\s*(,|$))",
            "captures": {"1": {"name": "support.class.dialog.dmis"}},
        },
        # ---------------------------------------------------------------
        "label-reference": {
            "patterns": [
                {
                    "match": r"(\()\s*(EXIT)\s*(\))",
                    "captures": {
                        "1": {"name": "punctuation.definition.label.begin.dmis"},
                        "2": {"name": "constant.language.exit.dmis"},
                        "3": {"name": "punctuation.definition.label.end.dmis"},
                    },
                },
                {
                    "match": rf"(\()\s*({IDENT})\s*(\))",
                    "captures": {
                        "1": {"name": "punctuation.definition.label.begin.dmis"},
                        "2": {"name": "entity.name.function.label.dmis"},
                        "3": {"name": "punctuation.definition.label.end.dmis"},
                    },
                },
            ]
        },
        # ---------------------------------------------------------------
        "constant": {
            "patterns": [
                {"match": rf"\b({alt(FEATURE_TYPES)})\b",
                 "name": "support.type.feature.dmis"},
                {"match": rf"\b({alt(TOLERANCE_TYPES)})\b",
                 "name": "support.type.tolerance.dmis"},
                {"match": r"\b[ABC]-AXIS\b",
                 "name": "support.constant.axis.dmis"},
                {"match": rf"-?\b({alt(DIRECTIONS)})\b",
                 "name": "support.constant.direction.dmis"},
                {"match": rf"\b({alt(PARAMETERS)})\b",
                 "name": "support.constant.parameter.dmis"},
            ]
        },
        "number": {
            "match": r"(?<![\w.$])[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?\b",
            "name": "constant.numeric.dmis",
        },
        "operator": {
            "patterns": [
                {"match": r"<=|>=|<>|<|>", "name": "keyword.operator.comparison.dmis"},
                {"match": r"=", "name": "keyword.operator.assignment.dmis"},
                {"match": r"[-+*/]", "name": "keyword.operator.arithmetic.dmis"},
            ]
        },
        "punctuation": {
            "patterns": [
                {"match": ",", "name": "punctuation.separator.comma.dmis"},
                {"match": ";", "name": "punctuation.separator.index.dmis"},
                {"match": r"\|", "name": "punctuation.separator.dmis"},
                {"match": r"[\[\]]", "name": "punctuation.section.brackets.dmis"},
                {"match": r"[()]", "name": "punctuation.section.parens.dmis"},
            ]
        },
    },
}

out = pathlib.Path(__file__).resolve().parent.parent / "syntaxes" / "dmis.tmLanguage.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(grammar, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"geschrieben: {out}")
