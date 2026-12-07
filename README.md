# demistify READMEerth DMIS (WinWerth) für VS Code

Syntax-Highlighting, Snippets und Editor-Unterstützung für DMIS-Programme aus WinWerth.
Die Sprachregeln stammen aus dem Werth-Anwenderhandbuch „DMIS Programmierung“ (A 757d).

## Installation

In VS Code die Befehlspalette öffnen (`Strg+Umschalt+P`) und **„Extensions: Install from VSIX…“** wählen. Dann `werth-dmis-0.1.0.vsix` auswählen.

Danach werden Dateien mit der Endung `.dms` oder `.dmi` automatisch als **DMIS (WinWerth)** erkannt.

## Was hervorgehoben wird

| Bereich                        | Beispiele                                                    |
| ------------------------------ | ------------------------------------------------------------ |
| Kommentare `$$`, Header-Felder | `$$ Filename:`, `$$ Revision:`, Trennlinien `$$ ****`        |
| Ablaufsteuerung                | `IF`, `THEN`, `ELSE`, `JUMPTO`, `CALL`, `ONERROR`, `ONCANCEL`, `LOOP` |
| Struktur                       | `BEGIN / CHFILE`, `MACRO`, `ENDMAC`, `ENDFIL`, `INCLUDE`, `INSERT` |
| Definitionen                   | `FEAT`, `TOL`, `WINDEF`, `ALGDEF`, `LITDEF`, `FILDEF`, `SNSDEF`, `TRANS`, `ROTATE`, `DATSET` |
| Messen und Maschine            | `GOTO`, `MEAS`, `PTMEAS`, `ENDMES`, `SNSET`, `SNSLCT`, `ROTAB`, `CONST`, `OUTPUT`, … |
| System und Ausgabe             | `TEXT`, `FILE`, `SYSTEM`, `PROTOCOL`, `CAD`, `IMAGE`, `GRAPHIC`, `MENU`, `DIALOG` |
| Bezeichner                     | `F(…)`, `FA(…)`, `FC(…)`, `T(…)`, `D(…)`, `S(…)`, `VW/VA/VL/VF(…)`, `RT(…)` |
| Variablen                      | `$name`, Systemvariablen wie `$ERRORCODE`, `$CALLARG`, `$UPPREFIX` |
| Elementzugriff                 | `&Kreis_1\|D`, `&Gerade1\|X\|2`                              |
| Sprungmarken                   | `(label)` als Definition und als Sprungziel, `(EXIT)`        |
| Funktionen                     | `SQRT`, `SIN`, `ATAN`, `STRCMP`, `STRLEN`, `FILEEXIST`, `WRITEARRAY`, … |
| Strings                        | `'Text $var:3'` mit eingebetteten Variablen und Nachkommastellen, `##`-Kennung, `\BL`, `\CR` |
| Elementtypen, Toleranzarten    | `CIRCLE`, `CYLNDR`, `DISTB`, `DIAM`, `CIRCLTY`, …            |
| Zeilenfortsetzung              | `$` am Zeilenende                                            |

**Hinweis:** Laut Richtlinie werden DMIS-Befehle großgeschrieben. Deshalb erkennt das Highlighting Befehle nur in Großbuchstaben. Ein klein geschriebener Befehl bleibt farblos und fällt so als Abweichung auf. Dialog-Steuerelemente (`TextBox`, `OkButton`, …) werden dagegen unabhängig von der Schreibweise erkannt, weil sie im Handbuch gemischt geschrieben sind.

## Snippets

| Kürzel                   | Inhalt                                        |
| ------------------------ | --------------------------------------------- |
| `header`                 | Werth-Kommentar-Header + `BEGIN/END / CHFILE` |
| `chfile`                 | CHFILE-Block                                  |
| `macro`                  | Unterprogramm-Gerüst mit `$CALLARG`           |
| `h1`, `sep`              | Hauptüberschrift, Trennlinie                  |
| `if`, `ifthen`           | IF mit Sprung oder mit THEN/ELSE              |
| `onerror`                | Fehlerbehandlungs-Klammer                     |
| `testout`                | Testausgabe über `TestOut`                    |
| `meascircle`, `measprog` | Standard-Messung Kreis, n-Punkt-Messung       |
| `tol`                    | Toleranz + OUTPUT                             |
| `dialog`                 | Dialog-Gerüst                                 |
| `decl`                   | Variablendeklaration                          |

## Weitere Editor-Funktionen

- `Strg+#` kommentiert Zeilen mit `$$` aus und wieder ein.
- Code-Faltung für `BEGIN/END`, `MACRO/ENDMAC`, `MEAS/ENDMES` und `$$ #region`/`$$ #endregion`.
- Lineal bei Spalte 80 (maximale DMIS-Zeilenlänge).
- Dateikodierung: Windows-1252 mit automatischer Erkennung, damit Umlaute aus WinWerth-Dateien richtig angezeigt werden.

## Weiterentwickeln

Die Wortlisten stehen in `tools/build_grammar.py`. Nach einer Änderung neu erzeugen und paketieren:

```
python tools/build_grammar.py
npx @vscode/vsce package --allow-missing-repository --skip-license
```

## Release Notes


### 0.0.1

Initial release of demistify

### 0.0.2

Initial release of demistify

### 0.1.0

Help from Claude


---

## For more information

* [Visual Studio Code's Markdown Support](http://code.visualstudio.com/docs/languages/markdown)
* [Markdown Syntax Reference](https://help.github.com/articles/markdown-basics/)

* [Publish VS Code](https://code.visualstudio.com/api/working-with-extensions/publishing-extension#vsce)
* vsce package





