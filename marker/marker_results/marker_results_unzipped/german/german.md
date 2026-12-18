![](_page_0_Picture_0.jpeg)

## **Inhaltsverzeichnis**

- [1](#page-1-0) [Entwicklungsgeschichte](#page-1-0)
- [2](#page-3-0) [Versionen](#page-3-0)
- [3](#page-4-0) [Ziele](#page-4-0)
- [4](#page-4-1) [Datentypen und Strukturen](#page-4-1)
  - [4.1](#page-5-0) [Sammeltypen](#page-5-0)
  - [4.2](#page-6-1) [Objektsystem](#page-6-1)
- [5](#page-6-0) [Syntax](#page-6-0)
  - [5.1](#page-6-2) [Strukturierung durch Einrücken](#page-6-2)
  - [5.2](#page-7-0) [Funktionales Programmieren](#page-7-0)
  - [5.3](#page-8-0) [Ausnahmebehandlung](#page-8-0)
- [6](#page-9-0) [Standardbibliothek](#page-9-0)
- [7](#page-9-1) [Grafische Benutzeroberflächen \(GUI\)](#page-9-1)
  - [7.1](#page-10-0) [Beispiel zum Tkinter-Modul](#page-10-0)
    - [7.1.1](#page-10-2) [Weitere Beispiele](#page-10-2)
  - [7.2](#page-10-1) [Beispiel zum Turtle-Grafik-Modul](#page-10-1)
    - [7.2.1](#page-11-1) [Weitere Grafiken](#page-11-1)
- [8](#page-11-0) [Beispiel](#page-11-0)
- [9](#page-12-0) [Interaktive Benutzung](#page-12-0)
- [10](#page-12-1) [Implementierungen](#page-12-1)
- [11](#page-13-0) [Entwicklungsumgebung](#page-13-0)
- [12](#page-13-1) [Paketverwaltung](#page-13-1)
- [13](#page-13-2) [Verbreitung und Einsatz](#page-13-2)
  - [13.1](#page-13-3) [Kommerzieller Einsatz](#page-13-3)
  - [13.2](#page-14-1) [In der Lehre](#page-14-1)
  - [13.3](#page-14-2) [In der Wissenschaft](#page-14-2)
- [14](#page-14-0) [Ende von Python 2](#page-14-0)
- [15](#page-15-0) [Kritik](#page-15-0)
- [16](#page-15-1) [Literatur](#page-15-1)

## 17 Weblinks

- 17.1 Tutorials
  - 17.1.1 Für Anfänger
  - 17.1.2 Für Fortgeschrittene
  - 17.1.3 Für Kinder

18 Einzelnachweise

## Python (Programmiersprache)

**Python** ([ˈpʰaɪθn], [ˈpʰaɪθn], auf Deutsch auch [ˈpʰy:tɔn]) ist eine universell nutzbare, üblicherweise interpretierte, höhere Programmiersprache. [14] Sie hat den Anspruch, einen gut lesbaren, knappen Programmierstil zu fördern. [15] So werden beispielsweise Blöcke nicht durch geschweifte Klammern, sondern durch Einrückungen strukturiert.

Python unterstützt mehrere Programmierparadigmen, z. B. die objektorientierte, die aspektorientierte und die funktionale Programmierung. Ferner bietet es eine dynamische Typisierung. Wie viele dynamische Sprachen wird Python oft als Skriptsprache genutzt. Die Sprache weist ein offenes, gemeinschaftsbasiertes Entwicklungsmodell auf, das durch die gemeinnützige Python Software Foundation gestützt wird, die die Definition der Sprache in der Referenzumsetzung **CPython** pflegt.

## Entwicklungsgeschichte

Die Sprache wurde Anfang der 1990er Jahre von Guido van Rossum am Centrum Wiskunde & Informatica in Amsterdam als Nachfolger für die Programmier-Lehrsprache ABC entwickelt und war ursprünglich für das verteilte Betriebssystem Amoeba gedacht.

Der Name geht nicht, wie das Logo vermuten lässt, auf die gleichnamige Schlangengattung <u>Python</u> zurück, sondern bezog sich ursprünglich auf die englische Komikergruppe <u>Monty Python</u>. In der

**Python Basisdaten** Paradigmen: multiparadigmatisch: objektorientiert. prozedural (imperativ). funktional, strukturiert. reflektiert Erscheinungsjahr: 20. Februar 1991<sup>[1]</sup> **Designer:** Guido van Rossum<sup>[2]</sup> Entwickler: Python Software Foundation, Guido van Rossum<sup>[1]</sup> 3.15.2<sup>[3]</sup> (26. Oktober 2026) **Aktuelle Version** stark, dvnamisch **Typisierung:** ("Duck-Typing") CPython, Jython, Wichtige Implementierungen: IronPvthon, PvPv Beeinflusst von:  $ABC^{[4]}$ . Algol  $68^{[5]}$ . Modula-3[6], C[7], C++[6] Perl. Java<sup>[8]</sup>. Lisp<sup>[9]</sup>. Haskell<sup>[10]</sup>. APL <sup>[11]</sup>. CLU. Dvlan. ICON. Standard ML<sup>[11]</sup> **Beeinflusste:** Ruby, Cython Betriebssystem: Plattformunabhängig<sup>[12]</sup> Python Software Lizenz: Foundation License<sup>[13]</sup> www.pvthon.org (https://www.pvthon.org/)

Dokumentation finden sich daher auch einige Anspielungen auf Sketche aus dem <u>Flying Circus</u>. [16] Trotzdem etablierte sich die Assoziation zur Schlange, was sich unter anderem in der

Programmiersprache [Cobra](https://de.wikipedia.org/wiki/Cobra_(Programmiersprache))[\[17\]](#page-18-0) sowie dem Python-Toolkit "Boa"[\[18\]](#page-18-1) äußert. Die erste Vollversion erschien im Januar 1994 unter der Bezeichnung Python 1.0. Gegenüber früheren Versionen wurden einige Konzepte der funktionalen Programmierung implementiert, die allerdings später wieder aufgegeben wurden.[\[19\]](#page-18-2) Von 1995 bis 2000 erschienen neue Versionen, die fortlaufend als Python 1.1, 1.2 etc. bezeichnet wurden.

Python 2.0 erschien am 16. Oktober 2000. Neue Funktionen umfassten eine voll funktionsfähige [Garbage Collection](https://de.wikipedia.org/wiki/Garbage_Collection) (automatische Speicherbereinigung) und die Unterstützung für den [Unicode](https://de.wikipedia.org/wiki/Unicode)-Zeichensatz.[\[20\]](#page-18-3)

Python 3.0 (auch Python 3000) erschien am 3. Dezember 2008 nach längerer Entwicklungszeit. Es beinhaltete einige tiefgreifende Änderungen an der Sprache, etwa das Entfernen von Redundanzen bei Befehlssätzen und veralteten Konstrukten. Da Python 3.0 hierdurch teilweise inkompatibel zu früheren Versionen wurde,[\[21\]](#page-18-4) beschloss die *Python Software Foundation*, Python 2.7 parallel zu

![](_page_2_Picture_3.jpeg)

Pythons Designer, [Guido](https://de.wikipedia.org/wiki/Guido_van_Rossum) van [Rossum,](https://de.wikipedia.org/wiki/Guido_van_Rossum) am [PyCon](https://de.wikipedia.org/wiki/PyCon?action=edit&redlink=1) US 2024

Python 3 bis Ende 2019 weiter mit neuen Versionen zu unterstützen (für Hinweise zur letzten 2er-Version, zum Support-Ende und zur Migration siehe Abschnitt *[Ende von Python 2](#page-14-0)*).

## Versionen

| Version | Patchversion            | Veröffentlichung              | Ende des vollen<br>Supports | Ende der<br>Sicherheitskorrekturen |
|---------|-------------------------|-------------------------------|-----------------------------|------------------------------------|
| 0.9     | 0.9.9 <sup>[22]</sup>   | 20. Feb. 1991                 | 29. Juli 1993               |                                    |
| 1.0     | 1.0.4 <sup>[22]</sup>   | 26. Jan. 1994                 | 15. Feb. 1994               |                                    |
| 1.1     | 1.1.1 <sup>[22]</sup>   | 11. Okt. 1994                 | 10. Nov. 1994               |                                    |
| 1.2     |                         | 13. Apr. 1995 <sup>[22]</sup> | Unsupported                 |                                    |
| 1.3     |                         | 13. Okt. 1995 <sup>[22]</sup> | Unsupported                 |                                    |
| 1.4     |                         | 25. Okt. 1996 <sup>[22]</sup> | Unsupported                 |                                    |
| 1.5     | 1.5.2 <sup>[23]</sup>   | 3. Jan. 1998                  | 13. Apr. 1999               |                                    |
| 1.6     | 1.6.1 <sup>[23]</sup>   | 5. Sep. 2000 <sup>[24]</sup>  | Sep. 2000                   |                                    |
| 2.0     | 2.0.1 <sup>[25]</sup>   | 16. Okt. 2000 <sup>[26]</sup> | 22. Juni 2001               |                                    |
| 2.1     | 2.1.3 <sup>[25]</sup>   | 15. Apr. 2001 <sup>[27]</sup> | 9. Apr. 2002                |                                    |
| 2.2     | 2.2.3 <sup>[25]</sup>   | 21. Dez. 2001 <sup>[28]</sup> | 30. Mai 2003                |                                    |
| 2.3     | 2.3.7 <sup>[25]</sup>   | 29. Juni 2003 <sup>[29]</sup> | 11. März 2008               |                                    |
| 2.4     | 2.4.6 <sup>[25]</sup>   | 30. Nov. 2004 <sup>[30]</sup> | 19. Dez. 2008               |                                    |
| 2.5     | 2.5.6 <sup>[25]</sup>   | 19. Sep. 2006 <sup>[31]</sup> | 26. Mai 2011                |                                    |
| 2.6     | 2.6.9 <sup>[32]</sup>   | 1. Okt. 2008                  | 24. Aug. 2010               | 29. Okt. 2013                      |
| 2.7     | 2.7.18 <sup>[33]</sup>  | 3. Juli 2010                  | 1. Jan. 2020                | 1. Jan. 2020                       |
| 3.0     | 3.0.1[25][32][34]       | 3. Dez. 2008                  | 27. Juni 2009               | 27. Juni 2009                      |
| 3.1     | 3.1.5 <sup>[35]</sup>   | 27. Juni 2009                 | 12. Juni 2011               | 6. Apr. 2012                       |
| 3.2     | 3.2.6 <sup>[36]</sup>   | 20. Feb. 2011                 | 13. Mai 2013                | 20. Feb. 2016                      |
| 3.3     | 3.3.7 <sup>[37]</sup>   | 29. Sep. 2012                 | 8. März 2014                | 29. Sep. 2017                      |
| 3.4     | 3.4.10 <sup>[38]</sup>  | 16. März 2014                 | 9. Aug. 2017                | 18. März 2019                      |
| 3.5     | 3.5.10 <sup>[39]</sup>  | 13. Sep. 2015                 | 8. Aug. 2017                | 30. Sep. 2020                      |
| 3.6     | 3.6.15 <sup>[40]</sup>  | 23. Dez. 2016                 | 24. Dez. 2018               | 23. Dez. 2021                      |
| 3.7     | 3.7.17 <sup>[41]</sup>  | 27. Juni 2018                 | 27. Juni 2020               | 27. Juni 2023                      |
| 3.8     | 3.8.20 <sup>[42]</sup>  | 14. Okt. 2019                 | 3. Mai 2021                 | Okt. 2024                          |
| 3.9     | 3.9.21 <sup>[43]</sup>  | 5. Okt. 2020                  | 17. Mai 2022                | Okt. 2025                          |
| 3.10    | 3.10.16 <sup>[44]</sup> | 4. Okt. 2021                  | Mai 2023                    | Okt. 2026                          |
| 3.11    | 3.11.11 <sup>[45]</sup> | 24. Okt. 2022                 | Mai 2024                    | Okt. 2027                          |
| 3.12    | 3.12.10 <sup>[46]</sup> | 2. Okt. 2023                  | Mai 2025                    | Okt. 2028                          |
| 3.13    | 3.13.1 <sup>[47]</sup>  | 1. Okt. 2024                  | Okt. 2026                   | Okt. 2029                          |

| 3.14 | [48]<br>3.14.0 | 7. Okt. 2025 | Okt. 2027 | Okt. 2030 |
|------|----------------|--------------|-----------|-----------|
| 3.15 | [49]<br>3.15.0 | 1. Okt. 2026 | Okt. 2028 | Okt. 2031 |
| 3.16 | [50]<br>3.16.0 | 6. Okt. 2027 | Okt. 2029 | Okt. 2032 |

| Legende: | Ältere Version; nicht mehr | Ältere Version; noch | Aktuelle | Aktuelle     |
|----------|----------------------------|----------------------|----------|--------------|
|          | unterstützt                | unterstützt          | Version  | Vorabversion |

## **Ziele**

Python wurde mit dem Ziel größter Einfachheit und Übersichtlichkeit entworfen. Dies wird vor allem durch zwei Maßnahmen erreicht. Zum einen kommt die Sprache mit relativ wenigen [Schlüsselwörtern](https://de.wikipedia.org/wiki/Schl%C3%BCsselwort_(Programmierung)) aus.[\[51\]](#page-19-3) Zum anderen ist die Syntax reduziert und auf Übersichtlichkeit optimiert. Dadurch lassen sich Python-basierte Skripte deutlich knapper formulieren als in anderen Sprachen.[\[52\]](#page-20-0)

Van Rossum legte bei der Entwicklung großen Wert auf eine Standardbibliothek, die überschaubar und leicht erweiterbar ist. Dies war Ergebnis seiner schlechten Erfahrung mit der Sprache [ABC,](https://de.wikipedia.org/wiki/ABC_(Programmiersprache)) in der das Gegenteil der Fall ist.[\[53\]](#page-20-1) Dieses Konzept ermöglicht, in Python Module aufzurufen, die in anderen Programmiersprachen geschrieben wurden, etwa um Schwächen von Python auszugleichen. Beispielsweise können für zeitkritische Teile in maschinennäheren Sprachen wie [C](https://de.wikipedia.org/wiki/C_(Programmiersprache)) implementierte Routinen aufgerufen werden.[\[54\]](#page-20-2) Umgekehrt lassen sich mit Python Module und [Plug-ins](https://de.wikipedia.org/wiki/Plug-in) für andere Programme schreiben, die die entsprechende Unterstützung bieten. Dies ist unter anderem bei [Blender,](https://de.wikipedia.org/wiki/Blender_(Software)) [Cinema 4D,](https://de.wikipedia.org/wiki/Cinema_4D) [GIMP,](https://de.wikipedia.org/wiki/GIMP) [Maya,](https://de.wikipedia.org/wiki/Maya_(Software)) [Nuke](https://de.wikipedia.org/wiki/Nuke_(Software)), [OpenOffice](https://de.wikipedia.org/wiki/Apache_OpenOffice) bzw. [LibreOffice,](https://de.wikipedia.org/wiki/LibreOffice) [PyMOL](https://de.wikipedia.org/wiki/PyMOL), [SPSS](https://de.wikipedia.org/wiki/SPSS), [QGIS](https://de.wikipedia.org/wiki/QGIS) oder [KiCad](https://de.wikipedia.org/wiki/KiCad) der Fall.

Python ist eine Multi[paradigmens](https://de.wikipedia.org/wiki/Programmierparadigma)prache. Das bedeutet, Python zwingt den Programmierer nicht zu einem einzigen Programmierstil, sondern erlaubt, das für die jeweilige Aufgabe am besten geeignete Paradigma zu wählen. Objektorientierte und [strukturierte](https://de.wikipedia.org/wiki/Strukturierte_Programmierung) Programmierung werden vollständig unterstützt, funktionale und aspektorientierte Programmierung werden durch einzelne Elemente der Sprache unterstützt. Die Freigabe nicht mehr benutzter Speicherbereiche erfolgt durch [Referenzzählung.](https://de.wikipedia.org/wiki/Referenzz%C3%A4hlung) [Datentypen](https://de.wikipedia.org/wiki/Datentyp) werden dynamisch verwaltet, eine automatische statische [Typprüfung](https://de.wikipedia.org/wiki/Typsicherheit) wie z. B. bei [C++](https://de.wikipedia.org/wiki/C++) gibt es nicht. Jedoch unterstützt Python ab Version 3.5 optionale Typ-Annotationen, um eine statische Typprüfung mithilfe externer Software, wie zum Beispiel Mypy, zu vereinfachen.[\[55\]](#page-20-3)[\[56\]](#page-20-4)

## **Datentypen und Strukturen**

Python besitzt eine größere Anzahl von grundlegenden Datentypen. Neben der herkömmlichen [Arithmetik](https://de.wikipedia.org/wiki/Arithmetik) unterstützt es transparent auch beliebig große Ganzzahlen und [komplexe Zahlen](https://de.wikipedia.org/wiki/Komplexe_Zahl).

Die üblichen Zeichenkettenoperationen werden unterstützt. [Zeichenketten](https://de.wikipedia.org/wiki/Zeichenkette) sind in Python allerdings unveränderliche Objekte (wie auch in [Java\)](https://de.wikipedia.org/wiki/Java_(Programmiersprache)). Daher geben Operationen, die eine Zeichenkette verändern sollen – wie z. B. durch Ersetzen von Zeichen – immer eine neue Zeichenkette zurück.

In Python ist alles ein Objekt: Klassen, Typen, Methoden, Module etc. Der Datentyp ist jeweils an das Objekt (den *Wert*) gebunden und nicht an eine Variable, d. h. Datentypen werden dynamisch vergeben, so wie bei [Smalltalk](https://de.wikipedia.org/wiki/Smalltalk_(Programmiersprache)) oder [Lisp](https://de.wikipedia.org/wiki/Lisp) – und nicht wie bei Java.

Trotz der dynamischen Typverwaltung enthält Python eine gewisse Typprüfung. Diese ist strenger als bei [Perl,](https://de.wikipedia.org/wiki/Perl_(Programmiersprache)) aber weniger strikt als etwa bei [Objective CAML.](https://de.wikipedia.org/wiki/Objective_CAML) Implizite Umwandlungen nach dem [Duck-](https://de.wikipedia.org/wiki/Duck-Typing)[Typing](https://de.wikipedia.org/wiki/Duck-Typing)-Prinzip sind unter anderem für numerische Typen definiert, sodass man beispielsweise eine komplexe Zahl mit einer langen Ganzzahl ohne explizite Typumwandlung multiplizieren kann.

Mit dem Format-Operator % gibt es eine implizite Umwandlung eines Objekts in eine Zeichenkette. Der Operator == überprüft zwei Objekte auf (Wert-)Gleichheit. Der Operator is überprüft die tatsächliche [Identität](https://de.wikipedia.org/wiki/Identit%C3%A4t_(Logik)) zweier Objekte.[\[57\]](#page-20-0)

## **Sammeltypen**

Python besitzt mehrere *Sammeltypen*, darunter Listen, [Tupel](https://de.wikipedia.org/wiki/Tupel_(Informatik)), [Mengen](https://de.wikipedia.org/wiki/Menge_(Datenstruktur)) (Sets) und [assoziative Arrays](https://de.wikipedia.org/wiki/Assoziatives_Datenfeld) (Dictionaries). Listen, Tupel und Zeichenketten sind *Folgen* (Sequenzen, [Felder](https://de.wikipedia.org/wiki/Feld_(Datentyp)))

![](_page_5_Figure_4.jpeg)

Datentypen und Strukturen

und kennen fast alle die gleichen Methoden: Über die Zeichen einer Kette kann man ebenso [iterieren](https://de.wikipedia.org/wiki/Iteration) wie über die Elemente einer Liste. Außerdem gibt es die unveränderlichen Objekte, die nach ihrer Erzeugung nicht mehr geändert werden können. Listen sind z. B. erweiterbare Felder, wohingegen Tupel und Zeichenketten eine feste Länge haben und unveränderlich sind.

Der Zweck solcher Unveränderlichkeit hängt z. B. mit den *Dictionaries* zusammen, einem Datentyp, der auch als *assoziatives Array* bezeichnet wird. Um die Datenkonsistenz zu sichern, müssen die *Schlüssel* eines *Dictionary* vom Typ "unveränderlich" sein. Die ins *Dictionary* eingetragenen *Werte* können dagegen von beliebigem Typ sein.

*Sets* sind Mengen von Objekten und in CPython ab Version 2.4 im Standardsprachumfang enthalten. Diese Datenstruktur kann beliebige (paarweise unterschiedliche) Objekte aufnehmen und stellt Mengenoperationen wie beispielsweise [Durchschnitt](https://de.wikipedia.org/wiki/Menge_(Mathematik)#Durchschnitt_(Schnittmenge,_Schnitt)), [Differenz](https://de.wikipedia.org/wiki/Mengenlehre#Differenz_und_Komplement) und [Vereinigung](https://de.wikipedia.org/wiki/Menge_(Mathematik)#Vereinigung_(Vereinigungsmenge)) zur Verfügung.

## **Objektsystem**

Das [Typsystem](https://de.wikipedia.org/wiki/Typsystem) von Python ist auf das Klassensystem abgestimmt. Obwohl die eingebauten Datentypen genau genommen keine [Klassen](https://de.wikipedia.org/wiki/Klasse_(Objektorientierung)) sind, können Klassen von einem Typ [erben.](https://de.wikipedia.org/wiki/Vererbung_(Programmierung)) So kann man die Eigenschaften von Zeichenketten oder Wörterbüchern erweitern – auch von Ganzzahlen. Python unterstützt [Mehrfachvererbung.](https://de.wikipedia.org/wiki/Mehrfachvererbung)

Die Sprache unterstützt direkt den Umgang mit Typen und Klassen. Typen können ausgelesen (ermittelt) und verglichen werden und verhalten sich wie Objekte – tatsächlich sind die Typen (wie in Smalltalk) selbst ein Objekt. Die Attribute eines Objektes können als Wörterbuch extrahiert werden.

## **Syntax**

Eines der Entwurfsziele für Python war die gute Lesbarkeit des Quellcodes. Die Anweisungen benutzen häufig englische Schlüsselwörter, wo andere Sprachen Symbole einsetzen (z. B. or statt ||). Für [strukturierte Programmierung](https://de.wikipedia.org/wiki/Strukturierte_Programmierung) besitzt Python die folgenden Elemente:

- Schleifen (wiederholte Ausführung):
  - for … else zur Iteration über die Elemente einer Sequenz
  - while … else zur Wiederholung, solange ein Ausdruck den Boolean-Wert True hat
- Verzweigungen (bedingte Ausführung):
  - if … elif … else für bedingte Verzweigungen
  - match … case … if für strukturiertes [Pattern Matching](https://de.wikipedia.org/wiki/Pattern_Matching#Programmierung)
- Exceptions (Ausführung im Fehlerfall):
  - try … except … else … finally für Ausnahmebehandlungen
  - with zum Ausführen eines Blocks mit einem Kontext-Manager

Im Gegensatz zu vielen anderen Sprachen können for- und while-Schleifen einen else-Zweig haben. Dieser wird nur ausgeführt, wenn die Schleife vollständig durchlaufen und nicht mittels break, return oder einer Ausnahme abgebrochen wurde.

## **Strukturierung durch Einrücken**

Python benutzt wie [Miranda](https://de.wikipedia.org/wiki/Miranda_(Programmiersprache)) und [Haskell](https://de.wikipedia.org/wiki/Haskell_(Programmiersprache)) [Einrückungen](https://de.wikipedia.org/wiki/Einr%C3%BCckungsstil) als Strukturierungselement. Diese Idee wurde erstmals von [Peter J. Landin](https://de.wikipedia.org/wiki/Peter_J._Landin) vorgeschlagen und von ihm *off-side rule* ("Abseitsregel") genannt. In den meisten anderen Programmiersprachen werden Blöcke durch Klammern oder Schlüsselwörter markiert, während unterschiedlich große [Leerräume](https://de.wikipedia.org/wiki/Leerraum) außerhalb von Zeichenketten keine spezielle Semantik tragen. Laut van Rossum verhindert Einrückung als Teil der Sprachsyntax Missverständnisse des Programmierers, spart Raum im Vergleich zu Einrückungskonventionen, die Klammern in eine eigene Zeile setzen und setzt [Stil](https://de.wikipedia.org/wiki/Einr%C3%BCckungsstil)-Diskussionen ein Ende.[\[58\]](#page-20-0)

Hierzu als Beispiel die Berechnung der [Fakultät](https://de.wikipedia.org/wiki/Fakult%C3%A4t_(Mathematik)) einer Ganzzahl, einmal in [C](https://de.wikipedia.org/wiki/C_(Programmiersprache)) und einmal in Python:

Fakultätsfunktion in C:

```
int factorial(int x) {
    if (x <= 1) {
        return 1;
    }
    return x * factorial(x - 1);
}
```

Die gleiche Funktion in Python:

```
def factorial(x):
    if x <= 1:
        return 1
    return x * factorial(x - 1)
```

Es ist jedoch darauf zu achten, die Einrückungen im gesamten Programmtext gleich zu gestalten. Die gemischte Verwendung von Leerzeichen und [Tabulatorzeichen](https://de.wikipedia.org/wiki/Tabulatorzeichen) kann zu Problemen führen, da der Python-Interpreter Tabulatoren im Abstand von acht Leerzeichen annimmt. Je nach Konfiguration des Editors können Tabulatoren optisch mit weniger als acht Leerzeichen dargestellt werden, was zu Syntaxfehlern oder ungewollter Programmstrukturierung führen kann. Als vorbeugende Maßnahme kann man den Editor Tabulatorzeichen durch eine feste Anzahl von Leerzeichen ersetzen lassen. Die Python-Distribution enthält in der Standardbibliothek das Modul *tabnanny*, welches die Vermischung von Tabulator- und Leerzeichen zu erkennen und beheben hilft.

Man kann die Fakultätsfunktion aber auch wie in C einzeilig mit [ternärem Operator](https://de.wikipedia.org/wiki/Tern%C3%A4rer_Operator) formulieren:

Die Fakultätsfunktion in C:

```
int factorial(int x) {
    return x <= 1 ? 1 : x * factorial(x - 1);
}
```

Die Fakultätsfunktion in Python:

```
def factorial(x):
    return 1 if x <= 1 else x * factorial(x - 1)
```

## **Funktionales Programmieren**

Coconut[\[59\]](#page-20-0) und andere Erweiterungen erleichtern das funktionale Programmieren in Python. Darüber hinaus lässt sich dies auch mit dem herkömmlichen Python realisieren:

Ausdrucksstarke syntaktische Elemente zur funktionalen Programmierung vereinfachen das Arbeiten mit Listen und anderen Sammeltypen. Eine solche Vereinfachung ist die Listennotation, die aus der funktionalen Programmiersprache Haskell stammt; hier bei der Berechnung der ersten fünf Zweierpotenzen:

```
zahlen = [1, 2, 3, 4, 5]
zweierpotenzen = [2 ** n for n in zahlen]
```

Weil in Python Funktionen als Argumente auftreten dürfen, kann man auch ausgeklügeltere Konstruktionen ausdrücken, wie den [Continuation-Passing Style](https://de.wikipedia.org/wiki/Continuation-Passing_Style).

Pythons Schlüsselwort lambda könnte manche Anhänger der funktionalen Programmierung fehlleiten. Solche lambda-Blöcke in Python können nur Ausdrücke enthalten, aber keine Anweisungen. Damit werden solche Anweisungen generell nicht verwendet, um eine Funktion zurückzugeben. Die übliche Vorgehensweise ist stattdessen, den Namen einer lokalen Funktion zurückzugeben. Das folgende Beispiel zeigt dies anhand einer einfachen Funktion nach den Ideen von [Haskell Brooks Curry](https://de.wikipedia.org/wiki/Haskell_Brooks_Curry):

```
def add_and_print_maker(x):
    def temp(y):
        print(f'{x} + {y} = {x + y}')
    return temp
```

Damit ist auch [Currying](https://de.wikipedia.org/wiki/Currying) auf einfache Art möglich, um generische Funktionsobjekte auf problemspezifische herunterzubrechen. Hier ein einfaches Beispiel:

```
def curry(func, known_argument):
    return lambda unknown_argument: func(unknown_argument, known_argument)
```

Wird die curry-Funktion aufgerufen, erwartet diese eine Funktion mit zwei notwendigen Parametern sowie die Parameterbelegung für den zweiten Parameter dieser Funktion. Der Rückgabewert von curry ist eine Funktion, die das Gleiche tut wie func, aber nur noch einen Parameter benötigt.

[Closures](https://de.wikipedia.org/wiki/Closure_(Funktion)) sind mit den o. g. Mechanismen in Python ebenfalls einfach möglich. Ein simples Beispiel für einen [Stack](https://de.wikipedia.org/wiki/Stapelspeicher), intern durch eine Liste repräsentiert:

```
def stack():
    l = []
    def pop():
        if not is_empty():
            return l.pop()
    def push(element):
        l.append(element)
    def is_empty():
        return len(l) == 0
    return pop, push, is_empty
pop, push, is_empty = stack()
```

Auf diese Weise erhält man die drei Funktionsobjekte pop, push, is\_empty, um den Stack zu modifizieren bzw. auf enthaltene Elemente zu prüfen, ohne dabei auf l direkt zuzugreifen.

## **Ausnahmebehandlung**

Python nutzt ausgiebig die [Ausnahmebehandlung](https://de.wikipedia.org/wiki/Ausnahmebehandlung) (englisch *exception handling*) als ein Mittel, um Fehlerbedingungen zu testen. Dies ist so weit in Python integriert, dass es teilweise sogar möglich ist, [Syntaxfehler](https://de.wikipedia.org/wiki/Syntaxfehler) abzufangen und zur Laufzeit zu behandeln.

Ausnahmen haben einige Vorteile gegenüber anderen beim Programmieren üblichen Verfahren der Fehlerbehandlung (wie z. B. Fehler-Rückgabewerte und globale Statusvariablen). Sie sind [Thread](https://de.wikipedia.org/wiki/Thread_(Informatik))-sicher und können leicht bis in die höchste Programmebene weitergegeben oder an einer beliebigen anderen Ebene der Funktionsaufruffolge behandelt werden. Der korrekte Einsatz von Ausnahmebehandlungen beim Zugriff auf dynamische Ressourcen erleichtert es zudem, bestimmte auf [Race Conditions](https://de.wikipedia.org/wiki/Race_Condition) basierende Sicherheitslücken zu vermeiden, die entstehen können, wenn Zugriffe auf bereits veralteten Statusabfragen basieren.

Der Python-Ansatz legt den Einsatz von Ausnahmen nahe, wann immer eine Fehlerbedingung entstehen könnte. Nützlich ist dieses Prinzip beispielsweise bei der Konstruktion robuster Eingabeaufforderungen:

```
while True:
num = input("Eine ganze Zahl eingeben: ")
try:
    num = int(num)
except ValueError:
    print("Eine _Zahl_, bitte!")
else:
    break
```

Dieses Programmstück fragt den Benutzer so lange nach einer Zahl, bis dieser eine Zeichenfolge eingibt, die sich per int() in eine Ganzzahl konvertieren lässt. Durch die Ausnahmebehandlung wird hier vermieden, dass eine Fehleingabe zu einem [Laufzeitfehler](https://de.wikipedia.org/wiki/Laufzeitfehler) führt, der das Programm zum Abbruch zwingt.

Ebenso kann auch das hier nicht berücksichtigte [Interrupt](https://de.wikipedia.org/wiki/Interrupt)-Signal (SIGINT, häufig Strg+C) mittels Ausnahmebehandlung in Python abgefangen und behandelt werden (except KeyboardInterrupt: …).

## **Standardbibliothek**

Die mächtige [Standardbibliothek](https://de.wikipedia.org/wiki/Standardbibliothek) ist eine der größten Stärken von Python, wodurch es sich für viele Anwendungen eignet. Der überwiegende Teil davon ist plattformunabhängig, so dass auch größere Python-Programme oft auf [Unix](https://de.wikipedia.org/wiki/Unix), [Windows](https://de.wikipedia.org/wiki/Microsoft_Windows), [macOS](https://de.wikipedia.org/wiki/MacOS) und anderen Plattformen ohne Änderung laufen. Die Module der Standardbibliothek können mit in C oder Python selbst geschriebenen Modulen ergänzt werden.

Die Standardbibliothek ist besonders auf Internetanwendungen zugeschnitten, mit der Unterstützung einer großen Anzahl von Standardformaten und -protokollen (wie [MIME](https://de.wikipedia.org/wiki/Multipurpose_Internet_Mail_Extensions) und [HTTP\)](https://de.wikipedia.org/wiki/Hypertext_Transfer_Protocol). Module zur Schaffung grafischer Benutzeroberflächen, zur Verbindung mit [relationalen Datenbanken](https://de.wikipedia.org/wiki/Relationale_Datenbank) und zur Manipulation [regulärer Ausdrücke](https://de.wikipedia.org/wiki/Regul%C3%A4rer_Ausdruck) sind ebenfalls enthalten.

## **Grafische Benutzeroberflächen (GUI)**

Mit Hilfe des mitgelieferten Moduls [Tkinter](https://de.wikipedia.org/wiki/Tkinter) kann in Python (wie in Perl und [Tcl\)](https://de.wikipedia.org/wiki/Tcl) schnell eine [grafische](https://de.wikipedia.org/wiki/Grafische_Benutzeroberfl%C3%A4che) [Benutzeroberfläche](https://de.wikipedia.org/wiki/Grafische_Benutzeroberfl%C3%A4che) (GUI) mit [Tk](https://de.wikipedia.org/wiki/Tk_(Toolkit)) erzeugt werden. Es gibt darüber hinaus eine Vielzahl von weiteren [Wrappern](https://de.wikipedia.org/wiki/Wrapper_(Software)) von anderen Anbietern. Sie stellen Anbindungen [\(englisch](https://de.wikipedia.org/wiki/Englische_Sprache) *language bindings*) zu [GUI-Toolkits](https://de.wikipedia.org/wiki/GUI-Toolkit) wie z. B. [PyGTK,](https://de.wikipedia.org/wiki/PyGTK) [PyQt,](https://de.wikipedia.org/wiki/PyQt) [wxPython,](https://de.wikipedia.org/wiki/WxPython) [PyObjC](https://de.wikipedia.org/wiki/PyObjC) und P[yFLTK](https://de.wikipedia.org/wiki/Fast_Light_Toolkit) zur Verfügung.

Neben Tkinter wird auch ein Modul zum Zeichnen von [Turtle-Grafiken](https://de.wikipedia.org/wiki/Turtle-Grafik) mitgeliefert.

## **Beispiel zum Tkinter-Modul**

→ *Hauptartikel: [Tkinter](https://de.wikipedia.org/wiki/Tkinter)*

![](_page_10_Picture_3.jpeg)

Beispiel für ein einfaches Tkinter-Fenster

```
from tkinter import *
fenster = Tk()
fenster.geometry("200x100")
label = Label(fenster, text="Hallo Welt!")
label.pack()
def befehl():
    fenster.destroy()
button = Button(fenster, text="OK", command=befehl)
button.pack()
fenster.mainloop()
```

## **Weitere Beispiele**

![](_page_10_Picture_7.jpeg)

![](_page_10_Picture_8.jpeg)

Text-Widget Label-Widget

![](_page_10_Picture_11.jpeg)

![](_page_10_Picture_12.jpeg)

Der Cäsar-Verschlüsseler (v1.1) Flip a coin (v1.3)

## **Beispiel zum Turtle-Grafik-Modul**

```
import turtle
from turtle import speed, reset, goto
reset()
speed(0)
turtle.x = -200
turtle.y = 200
```

![](_page_11_Picture_0.jpeg)

Ergebnis des angegebenen Quellcodes

```
while turtle.y != -200:
 goto(turtle.x, turtle.y)
 turtle.x = - turtle.x
 turtle.y = - turtle.y
 goto(turtle.x, turtle.y)
 goto(0, 0)
 turtle.y = - turtle.y
 turtle.x = - turtle.x
 turtle.y -= 5
```

## **Weitere Grafiken**

![](_page_11_Picture_4.jpeg)

Bunter Kreis

![](_page_11_Picture_6.jpeg)

![](_page_11_Picture_7.jpeg)

Stern Die Turtle zeichnet ein Quadrat

## **Beispiel**

Als nicht triviales Beispiel sei hier der kompakte Sortieralgorithmus [Quicksort](https://de.wikipedia.org/wiki/Quicksort) angegeben:

```
def quicksort(liste):
 if len(liste) <= 1:
     return liste
 pivotelement = liste.pop()
 links = [element for element in liste if element < pivotelement]
 rechts = [element for element in liste if element >= pivotelement]
 return quicksort(links) + [pivotelement] + quicksort(rechts)
```

Hier ermöglicht insbesondere die Listennotation für die Variablen *links* und *rechts* eine kompakte Darstellung. Zum Vergleich eine iterative Formulierung dieser zwei Zeilen:

```
...
links, rechts = [], [] # leere Listen für links und rechts anlegen
pivotelement = liste.pop() # das letzte Element aus der Liste nehmen als Referenz
for element in liste: # die restlichen Elemente der Liste durchlaufen ...
```

```
if element < pivotelement: # ... und mit dem Pivot-Element vergleichen
           links.append(element) # wenn kleiner, dann an linke Liste anhängen
       else:
           rechts.append(element) # ansonsten, wenn nicht kleiner, dann an rechte Liste anhängen
...
```

Dies ist nur ein Beispiel für die gesparte Schreibarbeit durch die Listennotation. Tatsächlich ist in diesem Fall die iterative Formulierung die schnellere, da pro Durchgang nur einmal über das Feld "liste" iteriert wird und nicht zweimal wie in der Listennotation.

## **Interaktive Benutzung**

So wie [Lisp](https://de.wikipedia.org/wiki/Lisp), [Ruby,](https://de.wikipedia.org/wiki/Ruby_(Programmiersprache)) [Groovy](https://de.wikipedia.org/wiki/Groovy) und [Perl](https://de.wikipedia.org/wiki/Perl_(Programmiersprache)) unterstützt der Python-Interpreter auch einen *interaktiven Modus*, in dem Ausdrücke am Terminal eingegeben und die Ergebnisse sofort betrachtet werden können. Das ist nicht nur für Neulinge angenehm, die die Sprache lernen, sondern auch für erfahrene Programmierer: Code-Stückchen können interaktiv ausgiebig getestet werden, bevor man sie in ein geeignetes Programm aufnimmt.

Darüber hinaus steht mit Python Shell ein [Kommandozeileninterpreter](https://de.wikipedia.org/wiki/Kommandozeileninterpreter) für verschiedene [unixoide](https://de.wikipedia.org/wiki/Unixoid) [Computer-Betriebssysteme](https://de.wikipedia.org/wiki/Betriebssystem) zur Verfügung, der neben klassischen Unix-[Shellkommandos](https://de.wikipedia.org/wiki/Kommandozeile) auch direkte Eingaben in Python-Form verarbeiten kann. [IPython](https://de.wikipedia.org/wiki/IPython) ist eine populäre interaktive Python-Shell mit stark erweiterter Funktionalität.

## **Implementierungen**

## **Interpreter**

CPython ist die *offizielle* oder *Referenzimplementierung* der Programmiersprache Python und deren [Interpreter.](https://de.wikipedia.org/wiki/Interpreter)

Daneben gibt es einen in [Java](https://de.wikipedia.org/wiki/Java_(Programmiersprache)) implementierten Python-Interpreter namens [Jython](https://de.wikipedia.org/wiki/Jython), mit dem die Bibliothek der [Java-Laufzeitumgebung](https://de.wikipedia.org/wiki/Java-Laufzeitumgebung) für Python verfügbar gemacht wird.

## **Compiler**

Außer den oben genannten Interpretern existieren [Compiler](https://de.wikipedia.org/wiki/Compiler), die Python-Code in eine andere Programmiersprache übersetzen.

Mit [Cython](https://de.wikipedia.org/wiki/Cython) kann Python-Code in effiziente C-Erweiterungen übersetzt oder externer C++- oder C-Code angebunden werden.

Ebenso existiert der Compiler [IronPython](https://de.wikipedia.org/wiki/IronPython) für die [.Net-Framework-](https://de.wikipedia.org/wiki/.Net-Framework) bzw. [Mono](https://de.wikipedia.org/wiki/Mono_(Software))-Plattform.

Um Python als Skriptsprache für Programme in [C++](https://de.wikipedia.org/wiki/C++) zu nutzen, werden zumeist die [Boost-](https://de.wikipedia.org/wiki/Boost_(C++-Bibliothek))Python-Bibliothek oder (in neueren Projekten) Cython verwendet.

Ein Python-[Parser](https://de.wikipedia.org/wiki/Parser) für [Parrot](https://de.wikipedia.org/wiki/Parrot) und ein in Python geschriebener [Just-in-time-Compiler](https://de.wikipedia.org/wiki/Just-in-time-Kompilierung) für Python, [PyPy,](https://de.wikipedia.org/wiki/PyPy) welcher von der EU gefördert wurde, sind ebenfalls in Entwicklung.

Auch die Python-Variante *Pyston* verwendet Just-in-time-Compilierung und beschleunigt so die Ausführung von Python-Programmen.[\[60\]](#page-20-0)

Außerdem existiert ein Python-Interpreter für [Mikrocontroller](https://de.wikipedia.org/wiki/Mikrocontroller) namens [MicroPython.](https://de.wikipedia.org/wiki/MicroPython) [\[61\]](#page-20-1)

## **Entwicklungsumgebung**

Neben [IDLE](https://de.wikipedia.org/wiki/IDLE), das oft mit Python installiert wird und hauptsächlich aus einer Textumgebung und einer [Shell](https://de.wikipedia.org/wiki/Shell_(Betriebssystem)) besteht, wurden auch einige vollwertige [Entwicklungsumgebungen](https://de.wikipedia.org/wiki/Integrierte_Entwicklungsumgebung) (IDEs) für Python entwickelt, beispielsweise [Eric Python IDE,](https://de.wikipedia.org/wiki/Eric_Python_IDE) [Spyder](https://de.wikipedia.org/wiki/Spyder_(Software)) oder [PyCharm.](https://de.wikipedia.org/wiki/PyCharm) Weiterhin gibt es [Plug-ins](https://de.wikipedia.org/wiki/Plug-in) für größere IDEs wie [Eclipse,](https://de.wikipedia.org/wiki/Eclipse_(IDE)) [Visual Studio](https://de.wikipedia.org/wiki/Visual_Studio), [IntelliJ IDEA](https://de.wikipedia.org/wiki/IntelliJ_IDEA)[\[62\]](#page-20-2) und [NetBeans.](https://de.wikipedia.org/wiki/NetBeans_IDE) Texteditoren für Programmierer wie [Vim](https://de.wikipedia.org/wiki/Vim) und [Emacs](https://de.wikipedia.org/wiki/Emacs) lassen sich auch für Python anpassen: Ein einfacher Python-Mode ist bereits integriert, und komfortablere Erweiterungen können hinzugefügt werden.

Für die verschiedenen [GUI-Toolkits](https://de.wikipedia.org/wiki/GUI-Toolkit), wie z. B. [Tkinter](https://de.wikipedia.org/wiki/Tkinter) [\(GUI-Builder](https://de.wikipedia.org/wiki/GUI-Builder)), [WxPython](https://de.wikipedia.org/wiki/WxPython) (wxGlade), [PyQt](https://de.wikipedia.org/wiki/PyQt) ([Qt](https://de.wikipedia.org/wiki/Qt_Designer) [Designer\)](https://de.wikipedia.org/wiki/Qt_Designer), PySide, [PyGTK](https://de.wikipedia.org/wiki/PyGTK) ([Glade\)](https://de.wikipedia.org/wiki/Glade_(Programmierwerkzeug)), [Kivy](https://de.wikipedia.org/wiki/Kivy) oder [PyFLTK](https://de.wikipedia.org/wiki/PyFLTK) gibt es teils eigene Editoren, mit denen sich grafische Benutzeroberflächen auf vergleichsweise einfache Art aufbauen lassen.

## **Paketverwaltung**

Python unterstützt die Erstellung von Paketen; dabei helfen *distutils* und *setuptools*. Die Pakete werden auf PyPI, dem Python Package Index, gespeichert und von dort zur Installation abgerufen. Als Paketmanager wird üblicherweise [pip](https://de.wikipedia.org/wiki/Pip_(Python)) oder auf alten Systemen auch *easy\_install* eingesetzt. Paketversionen der [Anaconda \(Python-Distribution\)](https://de.wikipedia.org/wiki/Anaconda_(Python-Distribution)) werden von der [Paketverwaltung](https://de.wikipedia.org/wiki/Paketverwaltung) *[conda](https://de.wikipedia.org/wiki/Conda_(Paketverwaltung))* verwaltet.[\[63\]](#page-20-3)

## **Verbreitung und Einsatz**

Python ist für die meisten gängigen Betriebssysteme frei erhältlich und bei den meisten Linux-Distributionen im Standardumfang enthalten. Um Python in Webserver einzubinden, wird Webserverumgreifend [WSGI](https://de.wikipedia.org/wiki/Web_Server_Gateway_Interface) verwendet, welches die Nachteile von [CGI](https://de.wikipedia.org/wiki/Common_Gateway_Interface) umgeht. WSGI stellt eine universelle Schnittstelle zwischen Webserver und Python(-Framework) zur Verfügung.

Eine Reihe von Web-Application[-Frameworks](https://de.wikipedia.org/wiki/Framework) nutzt Python, darunter [Django,](https://de.wikipedia.org/wiki/Django_(Framework)) Pylons, [SQLAlchemy,](https://de.wikipedia.org/wiki/SQLAlchemy) TurboGears, [web2py,](https://de.wikipedia.org/wiki/Web2py) [Flask](https://de.wikipedia.org/wiki/Flask) und [Zope](https://de.wikipedia.org/wiki/Zope_(Webanwendungsserver)). Ferner gibt es einen Python-Interpreter für das [Symbian-](https://de.wikipedia.org/wiki/Symbian-Plattform)Betriebssystem, so dass Python auf verschiedenen [Mobiltelefonen](https://de.wikipedia.org/wiki/Mobiltelefon) verfügbar ist. In der Version 2.5.1 ist Python ein Bestandteil von [AmigaOS](https://de.wikipedia.org/wiki/AmigaOS) 4.0.

## **Kommerzieller Einsatz**

Bekannte kommerzielle Projekte, etwa [Google Suche](https://de.wikipedia.org/wiki/Google_Suche) und [YouTube,](https://de.wikipedia.org/wiki/YouTube) basieren in Teilen auf Python.[\[64\]](#page-20-4) Auch in der Spieleindustrie findet die Sprache bisweilen Einsatz, etwa in *[EVE Online](https://de.wikipedia.org/wiki/EVE_Online)*, *[World in Conflict](https://de.wikipedia.org/wiki/World_in_Conflict)* und *[Civilization IV](https://de.wikipedia.org/wiki/Civilization_IV)*.

## **In der Lehre**

Python wird gern in der Lehre eingesetzt, da Python auf der einen Seite einsteigerfreundlich ist, auf der anderen Seite aber auch leistungsfähig und mächtig genug, um theoretische Grundlagen der Programmierung zu vermitteln und um moderne Anwendungen bis hin zu komplexen Datenanalysen, grafischer Programmierung oder Datenbankanwendungen zu entwickeln.[\[65\]](#page-20-0)[\[66\]](#page-20-1)[\[67\]](#page-20-2)[\[68\]](#page-20-3)[\[69\]](#page-20-4)[\[70\]](#page-20-5) Lehrbücher, die sich explizit an junge Menschen ohne Programmiererfahrung wenden, unterstützen und unterstreichen diese Entwicklung.[\[71\]](#page-20-6)

Im Rahmen des Projektes [100-Dollar-Laptop](https://de.wikipedia.org/wiki/100-Dollar-Laptop) wird Python als Standardsprache der Benutzeroberfläche verwendet. Da der 100-Dollar-Rechner für die Schulausbildung von Kindern konzipiert ist, soll bei Benutzung der dafür gestalteten [grafischen Benutzeroberfläche](https://de.wikipedia.org/wiki/Grafische_Benutzeroberfl%C3%A4che) "Sugar" auf Knopfdruck der gerade laufende Python-[Quellcode](https://de.wikipedia.org/wiki/Quellcode) angezeigt werden.[\[72\]](#page-20-7) Damit soll Kindern die Möglichkeit gegeben werden, die dahinter liegende Informationstechnik real zu erleben und nach Belieben "hinter die Kulissen" zu schauen.

Der Einplatinen-Computer [Raspberry Pi](https://de.wikipedia.org/wiki/Raspberry_Pi) *(Python Interpreter)* sollte ursprünglich mit einem im [ROM](https://de.wikipedia.org/wiki/ROM) integrierten Python-Interpreter ausgeliefert werden.[\[73\]](#page-20-8) Auch heute ist Python eine der bevorzugtesten Sprachen für den Raspberry Pi. Sein Standard-Betriebssystem [Raspberry Pi OS](https://de.wikipedia.org/wiki/Raspberry_Pi#Raspberry_Pi_OS) kommt mit einer großen Python-Bibliothek zur Ansteuerung der Hardware.

Python wird weltweit in der Informatikausbildung an Schulen und Universitäten eingesetzt. So steht inzwischen eine Reihe von (kostenlosen) didaktisch konzipierten Online-Lernplattformen zu Python für Schule und Selbststudium ab dem 6. Schuljahr zur Verfügung – meist in mehreren Sprachen. Der Online-Kurs *Computer Science Circles* z. B. wird von der Universität Waterloo in Kanada bereitgestellt. Die deutsche Version wird betrieben von den deutschen Bundesweiten Informatikwettbewerben.[\[74\]](#page-20-9) TigerJython, gehostet von der Pädagogischen Hochschule Bern, wird vor allem in der Schweiz im Informatikunterricht eingesetzt.[\[75\]](#page-21-0)

## **In der Wissenschaft**

In der [Wissenschaftsgemeinde](https://de.wikipedia.org/wiki/Wissenschaftsgemeinde) genießt Python große Verbreitung, hauptsächlich wegen des einfachen Einstiegs in die Programmierung und der großen Auswahl wissenschaftlicher Bibliotheken. Oft wird Python hier innerhalb eines [Jupyter Notebooks](https://de.wikipedia.org/wiki/Project_Jupyter#Jupyter_Notebook) genutzt.[\[76\]](#page-21-1) Numerische Rechnungen und die visuelle Aufbereitung der Ergebnisse in Graphen werden meist mit [NumPy](https://de.wikipedia.org/wiki/NumPy) und der [Matplotlib](https://de.wikipedia.org/wiki/Matplotlib) erledigt. [Anaconda](https://de.wikipedia.org/wiki/Anaconda_(Python-Distribution)) und [SciPy](https://de.wikipedia.org/wiki/SciPy) bündeln viele wissenschaftliche Python-Bibliotheken und machen sie somit einfacher zugänglich. Mit [TensorFlow,](https://de.wikipedia.org/wiki/TensorFlow) [Keras](https://de.wikipedia.org/wiki/Keras), [Scikit-learn,](https://de.wikipedia.org/wiki/Scikit-learn) [PyTorch](https://de.wikipedia.org/wiki/PyTorch) u. a. gibt es große Bibliotheken zur Forschung und Nutzung von [maschinellem Lernen](https://de.wikipedia.org/wiki/Maschinelles_Lernen) und [Deep Learning](https://de.wikipedia.org/wiki/Deep_Learning) (*[Künstliche Intelligenz](https://de.wikipedia.org/wiki/K%C3%BCnstliche_Intelligenz)*).

## **Ende von Python 2**

Die Unterstützung für Python 2 ist beendet. Die letzte 2er-Version war die 2.7.18 vom 20. April 2020;[\[77\]](#page-21-2)[\[78\]](#page-21-3) seit diesem Datum wird Python 2 nicht mehr unterstützt.[\[79\]](#page-21-4)[\[80\]](#page-21-5) Es gibt aber vielfältige und umfangreiche Dokumentationen zum Umstieg[\[81\]](#page-21-6)[\[82\]](#page-21-7)[\[83\]](#page-21-8) und auch Tools, die bei der Migration helfen[\[84\]](#page-21-9) oder es ermöglichen, Code zu schreiben, der mit Python 2 und 3 funktioniert.[\[85\]](#page-21-10)[\[86\]](#page-21-11)[\[87\]](#page-21-12)[\[88\]](#page-21-13)[\[89\]](#page-21-14)

## Kritik

Bei der Definition von Methoden muss der Parameter *self*, der der Instanz entspricht, deren Methode aufgerufen wird, explizit als Parameter angegeben werden. Dies wird von Andrew Kuchling, Autor und langjähriger Python-Entwickler<sup>[90]</sup>, als unelegant und nicht objektorientiert empfunden.<sup>[91]</sup> Python-Schöpfer van Rossum verweist hingegen darauf, dass es nötig sei, um bestimmte wichtige Konstrukte zu ermöglichen.<sup>[92]</sup> Einer der Python-Grundsätze lautet zudem "Explicit is better than implicit".<sup>[93]</sup>

Bis zur Version 3.0 wurde kritisiert, dass in einer Methodendefinition der Aufruf der Basisklassenversion derselben Methode die explizite Angabe der Klasse und Instanz erfordert. Dies wurde als Verletzung des DRY-Prinzips ("Don't repeat yourself") gesehen; außerdem behinderte es Umbenennungen. In Python 3.0 wurde dieser Kritikpunkt behoben. [94]

Auf <u>Multiprozessor</u>-Systemen behindert der sogenannte *Global Interpreter Lock (GIL)* von CPython die Effizienz von Python-Anwendungen, die <u>softwareseitiges Multithreading</u> benutzen. Diese Beschränkung existiert unter <u>Jython</u> oder <u>IronPython</u> nicht. Bislang war von offizieller Seite nicht geplant, den GIL zu ersetzen, beginnend mit Version 3.13 kann dieser nun aber mithilfe eines Flags deaktiviert werden. [95] Alternativ wird empfohlen, mehrere miteinander kommunizierende Prozesse anstelle von Threads zu verwenden. [96][97]

In den vorherrschenden Implementationen ist die Ausführungsgeschwindigkeit niedriger als bei vielen kompilierbaren Sprachen, [98] aber ähnlich wie bei Perl, [99] PHP, [100] Dart [101] und Ruby. [102] Das liegt zum Teil daran, dass bei der Entwicklung von CPython der Klarheit des Codes gegenüber der Geschwindigkeit Vorrang eingeräumt wird. [103] Man beruft sich dabei auf Autoritäten wie Donald Knuth und Tony Hoare, die von verfrühter Optimierung abraten. Wenn Geschwindigkeitsprobleme auftreten, die nicht durch Optimierung des Python-Codes gelöst werden können, [104] werden stattdessen JIT-Compiler wie PyPy verwendet oder zeitkritische Funktionen in maschinennähere Sprachen wie C oder Cython ausgelagert.

## Literatur

## Für den Einstieg

- Allen B. Downey: *Programmieren lernen mit Python*. 2. Auflage. O'Reilly, Köln (u. a.) 2014, ISBN 978-3-95561-806-3, S. 297.
- Bernd Klein: *Einführung in Python 3. Für Ein- und Umsteiger*. 4., vollst. überarb. Auflage. Hanser, München 2021, <u>ISBN 978-3-446-46379-0</u>, S. 600 (<u>Inhaltsverzeichnis (https://d-nb.info/1233374958/04</u>)).
- Thomas Theis: *Einstieg in Python. Ideal für Programmieranfänger geeignet*. 8. Auflage. Rheinwerk Computing, Bonn 2024, <u>ISBN 978-3-367-10123-8</u>, S. 484 (<u>Inhaltsverzeichnis (htt ps://d-nb.info/1312661534/04</u>)).
- Mark Lutz: *Learning Python*. 6. Auflage. O'Reilly, Sebastopol (u. a.) 2025, <u>ISBN 978-1-0981-7130-8</u>, S. 1128.
- Hans Petter Langtangen: *A Primer on Scientific Programming with Python.* (https://www.springer.com/978-3-662-49886-6/) 5. Auflage. Springer, 2016, ISBN 978-3-662-49886-6

- Mark Pilgrim, Florian Wollenschein: *Python 3 Intensivkurs*. 1. Auflage. Springer, 2010, [ISBN 978-3-642-04376-5](https://de.wikipedia.org/wiki/Special:BookSources/9783642043765) (Deutsche Übersetzung von *Dive Into Python 3* [google-books \(http://books.google.de/book](http://books.google.de/books?id=Va-HxHRndAUC&printsec=frontcover&dq=Python+3++Intensivkurs++Projekte+erfolgreich+realisieren&hl=de&ei=jEwfTeO2OMKDOuzP_f0I&sa=X&oi=book_result&ct=result&resnum=1&ved=0CCsQ6AEwAA#v=onepage&q&f=false) [s?id=Va-HxHRndAUC&printsec=frontcover&dq=Python+3++Intensivkurs++Projekte+erfolgr](http://books.google.de/books?id=Va-HxHRndAUC&printsec=frontcover&dq=Python+3++Intensivkurs++Projekte+erfolgreich+realisieren&hl=de&ei=jEwfTeO2OMKDOuzP_f0I&sa=X&oi=book_result&ct=result&resnum=1&ved=0CCsQ6AEwAA#v=onepage&q&f=false) [eich+realisieren&hl=de&ei=jEwfTeO2OMKDOuzP\\_f0I&sa=X&oi=book\\_result&ct=result&res](http://books.google.de/books?id=Va-HxHRndAUC&printsec=frontcover&dq=Python+3++Intensivkurs++Projekte+erfolgreich+realisieren&hl=de&ei=jEwfTeO2OMKDOuzP_f0I&sa=X&oi=book_result&ct=result&resnum=1&ved=0CCsQ6AEwAA#v=onepage&q&f=false) [num=1&ved=0CCsQ6AEwAA#v=onepage&q&f=false\)\)](http://books.google.de/books?id=Va-HxHRndAUC&printsec=frontcover&dq=Python+3++Intensivkurs++Projekte+erfolgreich+realisieren&hl=de&ei=jEwfTeO2OMKDOuzP_f0I&sa=X&oi=book_result&ct=result&resnum=1&ved=0CCsQ6AEwAA#v=onepage&q&f=false)
- Mark Pilgrim: *Dive Into Python 3*. 2. Auflage. Springer, 2009, [ISBN 1-4302-2415-0](https://de.wikipedia.org/wiki/Special:BookSources/1430224150) ([Download verfügbar \(https://www.diveintopython3.net/\)\)](https://www.diveintopython3.net/)
- John Paul Mueller: *Python programmieren lernen für Dummies*. 2. Auflage. Wiley, Weinheim 2018, [ISBN 978-3-527-71490-2](https://de.wikipedia.org/wiki/Special:BookSources/9783527714902), S. 407 ([bei der Deutschen Nationalbibliothek \(https://d-nb.i](https://d-nb.info/1156799929/04) [nfo/1156799929/04\)\)](https://d-nb.info/1156799929/04).
- Martina Glöde (Hrsg.): *Programmieren supereasy. Einfacher Einstieg in Scratch und Python*. Dorling Kindersley, München 2020, [ISBN 978-3-8310-3961-6](https://de.wikipedia.org/wiki/Special:BookSources/9783831039616), S. 224.
- Warren D. Sande; Carter Sande: *Hello World! Programmieren für Kids und andere Anfänger*. 2., akt. u. erw. Auflage. Hanser, München 2014, [ISBN 978-3-446-43806-4,](https://de.wikipedia.org/wiki/Special:BookSources/9783446438064) S. 475.
- Michael Bonacina: *Python 3 Programmieren für Einsteiger: Der leichte Weg zum Python-Experten*, 2. Auflage. BMU Verlag, Landshut 2019, [ISBN 978-3-96645-007-2](https://de.wikipedia.org/wiki/Special:BookSources/9783966450072).

## **Referenzen**

- Michael Weigend: *Python ge-packt*. 8. Auflage. mitp, Frechen 2020, [ISBN 978-3-7475-0194-](https://de.wikipedia.org/wiki/Special:BookSources/9783747501948) [8,](https://de.wikipedia.org/wiki/Special:BookSources/9783747501948) S. 656.
- Johannes Ernesti; Peter Kaiser: *Python 3. Das umfassende Handbuch*. 7., aktualisierte Auflage. Rheinwerk, Bonn 2023, [ISBN 978-3-8362-9129-3](https://de.wikipedia.org/wiki/Special:BookSources/9783836291293) ([rheinwerk-verlag.de \(https://ope](https://openbook.rheinwerk-verlag.de/python/index.html) [nbook.rheinwerk-verlag.de/python/index.html\)](https://openbook.rheinwerk-verlag.de/python/index.html) – OpenBook beim Verlag (5. Auflage)).
- Mark Lutz: *Python. Kurz & gut*. 5. Auflage. O'Reilly, Köln u. a. 2014, [ISBN 978-3-95561-770-](https://de.wikipedia.org/wiki/Special:BookSources/9783955617707) [7,](https://de.wikipedia.org/wiki/Special:BookSources/9783955617707) S. 270.

## **Weiterführendes**

- Luciano Ramalho: *Fluent Python. Clear, concise, and effective programming*. 2. Auflage. O'Reilly, Sebastopol CA u. a. 2022, [ISBN 978-1-4920-5635-5,](https://de.wikipedia.org/wiki/Special:BookSources/9781492056355) S. 983.
- Gregor Lingl: *Python für Kids*. 4. Auflage. bhv, 2010, [ISBN 3-8266-8673-X.](https://de.wikipedia.org/wiki/Special:BookSources/382668673X)
- Farid Hajji: *Das Python-Praxisbuch*. 1. Auflage. Addison-Wesley, 2008, [ISBN 978-3-8273-](https://de.wikipedia.org/wiki/Special:BookSources/9783827325433) [2543-3](https://de.wikipedia.org/wiki/Special:BookSources/9783827325433).
- Hans P. Langtangen: *Python Scripting for Computational Science*. 3. Auflage. Springer, 2008, [ISBN 3-540-43508-5](https://de.wikipedia.org/wiki/Special:BookSources/3540435085).
- Michael Weigend: *Objektorientierte Programmierung mit Python*. mitp-Verlag, 1. Auflage 2006, [ISBN 3-8266-0966-2](https://de.wikipedia.org/wiki/Special:BookSources/3826609662).
- Felix Bittmann: *Praxishandbuch Python 3. Konzepte der Programmierung verstehen und anwenden*. 1. Auflage. [Books on Demand,](https://de.wikipedia.org/wiki/Books_on_Demand) Norderstedt 2020, [ISBN 978-3-7519-0058-4,](https://de.wikipedia.org/wiki/Special:BookSources/9783751900584) S. 240 ([Inhaltsverzeichnis \(https://www.bod.de/booksample?json=http%3A%2F%2Fwww.bo](https://www.bod.de/booksample?json=http%3A%2F%2Fwww.bod.de%2Fgetjson.php%3Fobjk_id%3D3088612%26hash%3Dc7f93fc149a3fb3c3f93e527763ece0c) [d.de%2Fgetjson.php%3Fobjk\\_id%3D3088612%26hash%3Dc7f93fc149a3fb3c3f93e527763](https://www.bod.de/booksample?json=http%3A%2F%2Fwww.bod.de%2Fgetjson.php%3Fobjk_id%3D3088612%26hash%3Dc7f93fc149a3fb3c3f93e527763ece0c) [ece0c\)\)](https://www.bod.de/booksample?json=http%3A%2F%2Fwww.bod.de%2Fgetjson.php%3Fobjk_id%3D3088612%26hash%3Dc7f93fc149a3fb3c3f93e527763ece0c).

## **Weblinks**

- **[Commons: Python \(https://commons.wikimedia.org/wiki/Category:Python\\_\(programming\\_lan](https://commons.wikimedia.org/wiki/Category:Python_(programming_language)?uselang=de) [guage\)?uselang=de\)](https://commons.wikimedia.org/wiki/Category:Python_(programming_language)?uselang=de)** – Sammlung von Bildern, Videos und Audiodateien
- **[Wikibooks: Python 2 unter Linux](https://de.wikibooks.org/wiki/Python%20unter%20Linux)** Lern- und Lehrmaterialien
- [Offizielle Website \(https://www.python.org/\)](https://www.python.org/) (englisch)

CultRepo: *[Python: The Documentary – An origin story](https://www.youtube.com/watch?v=GfH4QL4VqJ0)* (https://www.youtube.com/watch?v= [GfH4QL4VqJ0\)](https://www.youtube.com/watch?v=GfH4QL4VqJ0) auf [YouTube](https://de.wikipedia.org/wiki/YouTube), 28. August 2025 (Dokumentarfilm über die Ursprünge der Programmiersprache Python mit ausführlichen Interviews mit u. a. Guido van Rossum; Laufzeit: 84:05 min).

## **Tutorials**

### **Für Anfänger**

- [Python Examples \(https://pythonexamples.org/\)](https://pythonexamples.org/) (englisch)
- [Online-Kurse und Tutorials für Python 2 und 3. \(https://www.python-kurs.eu/index.php\)](https://www.python-kurs.eu/index.php) Python-Kurs.eu
- [Online-Kurs. \(https://cscircles.cemc.uwaterloo.ca/using-website-de/\)](https://cscircles.cemc.uwaterloo.ca/using-website-de/) [University of Waterloo](https://de.wikipedia.org/wiki/University_of_Waterloo) (deutsch, englisch, französisch)
- [Practical programming for total beginners. \(https://automatetheboringstuff.com/\)](https://automatetheboringstuff.com/) Automate the Boring Stuff with Python (englisch)
- [Einstieg in Python \(https://www.informatik-aktuell.de/entwicklung/programmiersprachen/eins](https://www.informatik-aktuell.de/entwicklung/programmiersprachen/einstieg-in-python.html) [tieg-in-python.html\),](https://www.informatik-aktuell.de/entwicklung/programmiersprachen/einstieg-in-python.html) Michael Weigend (deutsch)
- [Python: Grafische Benutzeroberflächen für Python-Skripte erstellen \(https://www.informatik](https://www.informatik-aktuell.de/entwicklung/programmiersprachen/python-eine-schicke-oberflaeche-fuer-intelligente-skripte.html)[aktuell.de/entwicklung/programmiersprachen/python-eine-schicke-oberflaeche-fuer-intellige](https://www.informatik-aktuell.de/entwicklung/programmiersprachen/python-eine-schicke-oberflaeche-fuer-intelligente-skripte.html) [nte-skripte.html\)](https://www.informatik-aktuell.de/entwicklung/programmiersprachen/python-eine-schicke-oberflaeche-fuer-intelligente-skripte.html), Veikko Krypczyk (deutsch)

### **Für Fortgeschrittene**

- PythonProgramming.net: [Python-Tutorials für Data analysis, Machine learning & GUIs \(http](https://pythonprogramming.net/) [s://pythonprogramming.net/\)](https://pythonprogramming.net/) (englisch)
- PyData: [Python-Vorträge und -Tutorials für Data analysis, Machine learning etc. \(https://ww](https://www.youtube.com/user/PyDataTV/) [w.youtube.com/user/PyDataTV/\)](https://www.youtube.com/user/PyDataTV/) (englisch)
- Awesome Python: [Liste von Frameworks, Bibliotheken und Ressourcen, nach Themen](https://awesome-python.com/) [gegliedert \(https://awesome-python.com/\)](https://awesome-python.com/) (englisch)
- Python 3 Das umfassende Handbuch: [Rheinwerk openbook zu Python 3 \(https://openboo](https://openbook.rheinwerk-verlag.de/python/) [k.rheinwerk-verlag.de/python/\)](https://openbook.rheinwerk-verlag.de/python/) (deutsch)

#### **Für Kinder**

- [Snake Wrangling for Kids Learning to Program with Python \(https://theswissbay.ch/pdf/Ge](https://theswissbay.ch/pdf/Gentoomen%20Library/Programming/Python/Snake%20Wrangling%20for%20Kids%20-%20Learning%20to%20Program%20with%20Python%203%2C%20win-v0.7.7%20(2007).pdf) [ntoomen%20Library/Programming/Python/Snake%20Wrangling%20for%20Kids%20-%20Le](https://theswissbay.ch/pdf/Gentoomen%20Library/Programming/Python/Snake%20Wrangling%20for%20Kids%20-%20Learning%20to%20Program%20with%20Python%203%2C%20win-v0.7.7%20(2007).pdf) [arning%20to%20Program%20with%20Python%203%2C%20win-v0.7.7%20\(2007\).pdf\)](https://theswissbay.ch/pdf/Gentoomen%20Library/Programming/Python/Snake%20Wrangling%20for%20Kids%20-%20Learning%20to%20Program%20with%20Python%203%2C%20win-v0.7.7%20(2007).pdf) von Jason R. Briggs, für Kinder ab acht Jahren (englisch)
- [Schlangengerangel für Kinder Programmieren Lernen für Kinder \(https://biologie-lernprogr](https://biologie-lernprogramme.de/daten/media/swfk-de-win-2012-02.pdf) [amme.de/daten/media/swfk-de-win-2012-02.pdf\)](https://biologie-lernprogramme.de/daten/media/swfk-de-win-2012-02.pdf) (PDF; 2,1 MB) für Kinder ab acht Jahren (deutsch)

# **Einzelnachweise**

- 1. *[History and License Python documentation](https://docs.python.org/3/license.html)*. (https://docs.python.org/3/license.html) (abgerufen am 19. August 2016).
- 2. *[History and License Python documentation](https://docs.python.org/3/license.html)*. (https://docs.python.org/3/license.html) (abgerufen am 3. Juli 2019).

- 3. *[Python 3.15.2, 3.14.10, 3.13.18, 3.12.16 and 3.11.18 are out](https://blog.python.org/2026/10/python-3152-31410-31318-31216-31118/)*. (https://blog.python.org/2026/ [10/python-3152-31410-31318-31216-31118/\)](https://blog.python.org/2026/10/python-3152-31410-31318-31216-31118/) 26. Oktober 2026 (englisch, abgerufen am 26. Oktober 2026).
- 4. *Why was Python created in the first place?* [\(https://docs.python.org/faq/general.html#why-w](https://docs.python.org/faq/general.html#why-was-python-created-in-the-first-place) [as-python-created-in-the-first-place\)](https://docs.python.org/faq/general.html#why-was-python-created-in-the-first-place) Python Software Foundation (abgerufen am 22. März 2017).
- 5. *impythonist.wordpress.com*[. \(https://impythonist.wordpress.com/2014/02/16/open-heart-with](https://impythonist.wordpress.com/2014/02/16/open-heart-with-guido-van-rosuuma-lost-interview-of-python-creator-part2/) [-guido-van-rosuuma-lost-interview-of-python-creator-part2/\)](https://impythonist.wordpress.com/2014/02/16/open-heart-with-guido-van-rosuuma-lost-interview-of-python-creator-part2/) (abgerufen am 19. August 2016).
- 6. *Classes The Python Tutorial*[. \(https://docs.python.org/tutorial/classes.html\)](https://docs.python.org/tutorial/classes.html) Python Software Foundation.
- 7. *[An Introduction to Python for UNIX/C Programmers](https://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.38.2023)*. (https://citeseerx.ist.psu.edu/viewdoc/s [ummary?doi=10.1.1.38.2023\)](https://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.38.2023)
- 8. *peps.python.org*[. \(https://peps.python.org/pep-0318/\)](https://peps.python.org/pep-0318/)
- 9. *docs.python.org*[. \(https://docs.python.org/3.2/tutorial/controlflow.html\)](https://docs.python.org/3.2/tutorial/controlflow.html)
- 10. *Functional Programming HOWTO*[. \(https://docs.python.org/howto/functional.html\)](https://docs.python.org/howto/functional.html)
- 11. *docs.python.org*[. \(https://docs.python.org/3/library/itertools.html\)](https://docs.python.org/3/library/itertools.html)
- 12. *Download Python*[. \(https://www.python.org/downloads/\)](https://www.python.org/downloads/)
- 13. *[History and License Python documentation](https://docs.python.org/3/license.html)*. (https://docs.python.org/3/license.html)
- 14. *What is Python Good For?* [\(https://www.python.org/doc/faq/general/#what-is-python-good-fo](https://www.python.org/doc/faq/general/#what-is-python-good-for) [r\)](https://www.python.org/doc/faq/general/#what-is-python-good-for) In: *General Python FAQ.* Python Foundation, abgerufen am 5. September 2008 (englisch).
- 15. *What is Python? Executive Summary.* [\(https://www.python.org/doc/essays/blurb/\)](https://www.python.org/doc/essays/blurb/) In: *Python documentation.* Python Foundation, abgerufen am 21. März 2007 (englisch).
- 16. [Offizielle Python FAQ \(https://www.python.org/doc/faq/general/#why-is-it-called-python\),](https://www.python.org/doc/faq/general/#why-is-it-called-python) sowie [Python Tutorial, Kapitel 1 \(https://docs.python.org/3/tutorial/appetite.html\)](https://docs.python.org/3/tutorial/appetite.html)
- 17. *[The Cobra Programming Language.](http://cobra-language.com/)* (http://cobra-language.com/) In: *cobra-language.com.* (englisch).
- 18. *Boa Constructor home.* [\(https://boa-constructor.sourceforge.net/\)](https://boa-constructor.sourceforge.net/) In: *boaconstructor.sourceforge.net.* (englisch).
- 19. Guido van Rossum: *[Kommentar zur Entfernung einiger funktionaler Konzepte.](https://www.artima.com/weblogs/viewpost.jsp?thread=98196)* (https://www. [artima.com/weblogs/viewpost.jsp?thread=98196\)](https://www.artima.com/weblogs/viewpost.jsp?thread=98196) Abgerufen am 11. August 2014 (englisch).
- 20. A. Kuchling, Moshe Zadka: *Dokumentation Python 2.0.* [\(https://docs.python.org/2/whatsne](https://docs.python.org/2/whatsnew/2.0.html) [w/2.0.html\)](https://docs.python.org/2/whatsnew/2.0.html) Python Software Foundation, abgerufen am 11. August 2014 (englisch).
- 21. Guido van Rossum: *Dokumentation Python 3.0.* [\(https://docs.python.org/3.0/whatsnew/3.0.h](https://docs.python.org/3.0/whatsnew/3.0.html) [tml\)](https://docs.python.org/3.0/whatsnew/3.0.html) Python Software Foundation, 14. Februar 2009, abgerufen am 11. August 2014 (englisch).
- 22. Guido [van Rossum:](https://de.wikipedia.org/wiki/Guido_van_Rossum) *A Brief Timeline of Python.* [\(https://python-history.blogspot.com/2009/0](https://python-history.blogspot.com/2009/01/brief-timeline-of-python.html) [1/brief-timeline-of-python.html\)](https://python-history.blogspot.com/2009/01/brief-timeline-of-python.html) 20. Januar 2009, abgerufen am 29. November 2019 (englisch).
- 23. *Releases | Python.org.* [\(https://www.python.org/download/releases\)](https://www.python.org/download/releases) Abgerufen am 29. November 2019 (englisch).
- 24. Fred L. Jr. Drake: *[PEP 160 Python 1.6 Release Schedule.](https://peps.python.org/pep-0160/)* (https://peps.python.org/pep-01 [60/\)](https://peps.python.org/pep-0160/) 25. Juli 2000, abgerufen am 29. November 2019 (englisch).
- 25. *Download Python | Python.org.* [\(https://www.python.org/downloads/\)](https://www.python.org/downloads/) Abgerufen am 29. November 2019 (englisch).
- 26. Jeremy Hylton: *[PEP 200 Python 2.0 Release Schedule.](https://peps.python.org/pep-0200/)* (https://peps.python.org/pep-020 [0/\)](https://peps.python.org/pep-0200/) Abgerufen am 29. November 2019 (englisch).
- 27. Jeremy Hylton: *[PEP 226 Python 2.1 Release Schedule.](https://peps.python.org/pep-0226/)* (https://peps.python.org/pep-022 [6/\)](https://peps.python.org/pep-0226/) 16. Oktober 2000, abgerufen am 29. November 2019 (englisch).

- 28. Barry Warsaw, Guido van Rossum: *[PEP 251 Python 2.2 Release Schedule.](https://peps.python.org/pep-0251/)* (https://peps. [python.org/pep-0251/\)](https://peps.python.org/pep-0251/) 17. April 2001, abgerufen am 29. November 2019 (englisch).
- 29. Guido van Rossum: *[PEP 283 Python 2.3 Release Schedule.](https://peps.python.org/pep-0283/)* (https://peps.python.org/pep-[0283/\)](https://peps.python.org/pep-0283/) 27. Februar 2002, abgerufen am 29. November 2019 (englisch).
- 30. Barry Warsaw, Raymond Hettinger, Anthony Baxter: *[PEP 320 Python 2.4 Release](https://peps.python.org/pep-0320/) Schedule.* [\(https://peps.python.org/pep-0320/\)](https://peps.python.org/pep-0320/) 29. Juli 2003, abgerufen am 29. November 2019 (englisch).
- 31. Neal Norwitz, Guido van Rossum, Anthony Baxter: *[PEP 356 Python 2.5 Release](https://peps.python.org/pep-0356/) Schedule.* [\(https://peps.python.org/pep-0356/\)](https://peps.python.org/pep-0356/) 7. Februar 2006, abgerufen am 29. November 2019 (englisch).
- 32. Neal Norwitz, Barry Warsaw: *[PEP 361 Python 2.6 and 3.0 Release Schedule.](https://peps.python.org/pep-0361/)* (https://pep [s.python.org/pep-0361/\)](https://peps.python.org/pep-0361/) 29. Juni 2006, abgerufen am 29. November 2019 (englisch).
- 33. Benjamin Peterson: *[PEP 373 Python 2.7 Release Schedule.](https://peps.python.org/pep-0373/)* (https://peps.python.org/pep-[0373/\)](https://peps.python.org/pep-0373/) 3. November 2008, abgerufen am 20. April 2020 (englisch).
- 34. *[17. Development Cycle Python Developer's Guide.](https://devguide.python.org/devcycle/)* (https://devguide.python.org/devcycl [e/\)](https://devguide.python.org/devcycle/) Abgerufen am 29. November 2019 (englisch).
- 35. Benjamin Peterson: *[PEP 375 Python 3.1 Release Schedule.](https://peps.python.org/pep-0375/)* (https://peps.python.org/pep-[0375/\)](https://peps.python.org/pep-0375/) 8. Februar 2009, abgerufen am 29. November 2019 (englisch).
- 36. Georg Brandl: *[PEP 392 Python 3.2 Release Schedule.](https://peps.python.org/pep-0392/)* (https://peps.python.org/pep-039 [2/\)](https://peps.python.org/pep-0392/) 30. Dezember 2009, abgerufen am 29. November 2019 (englisch).
- 37. Georg Brandl: *[PEP 398 Python 3.3 Release Schedule.](https://peps.python.org/pep-0398/)* (https://peps.python.org/pep-039 [8/\)](https://peps.python.org/pep-0398/) 23. März 2011, abgerufen am 29. November 2019 (englisch).
- 38. Larry Hastings: *[PEP 429 Python 3.4 Release Schedule.](https://peps.python.org/pep-0429/)* (https://peps.python.org/pep-042 [9/\)](https://peps.python.org/pep-0429/) 17. Oktober 2012, abgerufen am 29. November 2019 (englisch).
- 39. Larry Hastings: *[PEP 478 Python 3.5 Release Schedule.](https://peps.python.org/pep-0478/)* (https://peps.python.org/pep-047 [8/\)](https://peps.python.org/pep-0478/) 22. September 2014, abgerufen am 17. März 2020 (englisch).
- 40. Ned Deily: *[PEP 494 Python 3.6 Release Schedule.](https://peps.python.org/pep-0494/)* (https://peps.python.org/pep-0494/) 30. Mai 2015, abgerufen am 23. Mai 2022 (englisch).
- 41. Ned Deily: *[PEP 537 Python 3.7 Release Schedule.](https://peps.python.org/pep-0537/)* (https://peps.python.org/pep-0537/) 23. Dezember 2016, abgerufen am 1. Februar 2023 (englisch).
- 42. Łukasz Langa: *[PEP 569 Python 3.8 Release Schedule.](https://peps.python.org/pep-0569/)* (https://peps.python.org/pep-056 [9/\)](https://peps.python.org/pep-0569/) 27. Januar 2018, abgerufen am 27. Dezember 2024 (englisch).
- 43. Łukasz Langa: *[PEP 596 Python 3.9 Release Schedule.](https://peps.python.org/pep-0596/)* (https://peps.python.org/pep-059 [6/\)](https://peps.python.org/pep-0596/) 13. Oktober 2020, abgerufen am 27. Dezember 2024 (englisch).
- 44. Pablo Salgado: *[PEP 619 Python 3.10 Release Schedule.](https://peps.python.org/pep-0619/)* (https://peps.python.org/pep-061 [9/\)](https://peps.python.org/pep-0619/) 25. Mai 2020, abgerufen am 27. Dezember 2024 (englisch).
- 45. Pablo Salgado: *[PEP 664 Python 3.11 Release Schedule.](https://peps.python.org/pep-0664/)* (https://peps.python.org/pep-066 [4/\)](https://peps.python.org/pep-0664/) 12. Juli 2021, abgerufen am 27. Dezember 2024 (englisch).
- 46. Thomas Wouters: *[PEP 693 Python 3.12 Release Schedule.](https://peps.python.org/pep-0693/)* (https://peps.python.org/pep-0 [693/\)](https://peps.python.org/pep-0693/) 24. Mai 2022, abgerufen am 27. Dezember 2024 (englisch).
- 47. Thomas Wouters: *[PEP 719 Python 3.13 Release Schedule.](https://peps.python.org/pep-0719/)* (https://peps.python.org/pep-0 [719/\)](https://peps.python.org/pep-0719/) 26. Mai 2023, abgerufen am 27. Dezember 2024 (englisch).
- 48. Hugo van Kemenade: *[PEP 745 Python 3.14 Release Schedule.](https://peps.python.org/pep-0745/)* (https://peps.python.org/p [ep-0745/\)](https://peps.python.org/pep-0745/) 24. April 2024, abgerufen am 27. Dezember 2024 (englisch).
- 49. Hugo van Kemenade: *[PEP 790 Python 3.15 Release Schedule.](https://peps.python.org/pep-0790/)* (https://peps.python.org/p [ep-0790/\)](https://peps.python.org/pep-0790/) 26. April 2025, abgerufen am 27. Dezember 2024 (englisch).
- 50. Savannah Ostrowski: *[PEP 826 Python 3.16 Release Schedule.](https://peps.python.org/pep-0826/)* (https://peps.python.org/p [ep-0826/\)](https://peps.python.org/pep-0826/) 23. Februar 2026, abgerufen am 27. Dezember 2024 (englisch).
- 51. *2. Lexical analysis.* [\(https://docs.python.org/3/reference/lexical\\_analysis.html#keywords\)](https://docs.python.org/3/reference/lexical_analysis.html#keywords) Abgerufen am 13. Dezember 2024 (englisch).

- 52. Marty Alchin: *Pro Python*. Hrsg.: Apress. 2010, [ISBN 978-1-4302-2757-1,](https://de.wikipedia.org/wiki/Special:BookSources/9781430227571) S. 6 (englisch).
- 53. Bill Venners: *Interview mit Guido van Rossum.* [\(https://www.artima.com/intv/pythonP.html\)](https://www.artima.com/intv/pythonP.html) Artima, 13. Januar 2003, abgerufen am 15. August 2014 (englisch).
- 54. *Verwendung fremdsprachiger Module.* [\(https://docs.python.org/3/extending/extending.html\)](https://docs.python.org/3/extending/extending.html) In: *Python.* Python Software Foundation, abgerufen am 8. August 2023 (englisch).
- 55. [Guido van Rossum,](https://de.wikipedia.org/wiki/Guido_van_Rossum) Ivan Levkivskyi: *[PEP 483 The Theory of Type Hints.](https://www.python.org/dev/peps/pep-0483/)* (https://www.pyth [on.org/dev/peps/pep-0483/\)](https://www.python.org/dev/peps/pep-0483/) Python Software Foundation, 19. Dezember 2014, abgerufen am 18. Oktober 2020 (englisch).
- 56. [Guido van Rossum,](https://de.wikipedia.org/wiki/Guido_van_Rossum) Jukka Lehtosalo, Łukasz Langa: *[PEP 484 Type Hints.](https://www.python.org/dev/peps/pep-0484/)* (https://www.py [thon.org/dev/peps/pep-0484/\)](https://www.python.org/dev/peps/pep-0484/) Python Software Foundation, 29. September 2014, abgerufen am 18. Oktober 2020 (englisch).
- 57. Mark Lutz, David Ascher: *Learning Python, 2nd Edition.* [\(http://my.safaribooksonline.com/05](http://my.safaribooksonline.com/0596002815) [96002815\)](http://my.safaribooksonline.com/0596002815) In: *Safari Books Online.* 23. Dezember 2003 (englisch).
- 58. *[Design and History FAQ Python 3 documentation.](https://docs.python.org/3/faq/design.html#why-does-python-use-indentation-for-grouping-of-statements)* (https://docs.python.org/3/faq/design.h [tml#why-does-python-use-indentation-for-grouping-of-statements\)](https://docs.python.org/3/faq/design.html#why-does-python-use-indentation-for-grouping-of-statements) Abgerufen am 7. Juli 2024.
- 59. [Coconut \(https://coconut-lang.org/\)](https://coconut-lang.org/) (Erweiterung zu Python)
- 60. *Pyston.* [\(https://www.pyston.org/\)](https://www.pyston.org/) Python Performance. Abgerufen am 18. September 2022.
- 61. *[MicroPython Python for microcontrollers.](https://micropython.org/)* (https://micropython.org/) In: *micropython.org.* (englisch).
- 62. *Python IntelliJ IDEA.* [\(https://www.jetbrains.com/help/idea/plugin-overview.html\)](https://www.jetbrains.com/help/idea/plugin-overview.html) In: *jetbrains.com.* 8. März 2021, abgerufen am 14. Januar 2023 (englisch).
- 63. *Conda documentation.* [\(https://conda.pydata.org/docs/\)](https://conda.pydata.org/docs/) Abgerufen am 25. Februar 2016 (englisch).
- 64. *Quotes about Python* [\(https://www.python.org/about/quotes/\)](https://www.python.org/about/quotes/). Abgerufen am 25. Juni 2011.
- 65. [Computer Science Circles \(https://cscircles.cemc.uwaterloo.ca/de/\)](https://cscircles.cemc.uwaterloo.ca/de/) ein kostenfreier Dienst des Centre for Education in Mathematics and Computing, University of Waterloo.
- 66. [Programmieren lernen mit Python \(https://appcamps.de/unterrichtsmaterial/programmieren](https://appcamps.de/unterrichtsmaterial/programmieren-mit-python/)[mit-python/\)](https://appcamps.de/unterrichtsmaterial/programmieren-mit-python/). App Camps gemeinnützige Unternehmergesellschaft, Hamburg
- 67. [Programming for Data Science with Python \(https://www.udacity.com/course/programming-f](https://www.udacity.com/course/programming-for-data-science-nanodegree--nd104) [or-data-science-nanodegree--nd104\),](https://www.udacity.com/course/programming-for-data-science-nanodegree--nd104) Udacity
- 68. [Einstieg ins Programmieren mit Python \(https://web2-unterricht.ch/2017/09/einstieg-ins-prog](https://web2-unterricht.ch/2017/09/einstieg-ins-programmieren-mit-python/) [rammieren-mit-python/\).](https://web2-unterricht.ch/2017/09/einstieg-ins-programmieren-mit-python/) Web 2 Unterricht, 3. September 2017
- 69. [Python die Programmiersprache für imperative und objektorientierte Programmierung \(htt](https://bildungsserver.berlin-brandenburg.de/inf-sek1-python-bb) [ps://bildungsserver.berlin-brandenburg.de/inf-sek1-python-bb\).](https://bildungsserver.berlin-brandenburg.de/inf-sek1-python-bb) Bildungsserver Berlin-Brandenburg
- 70. [Programmieren mit Python \(https://informatik.bildung-rp.de/fortbildung/fortbildungsmaterial/p](https://informatik.bildung-rp.de/fortbildung/fortbildungsmaterial/programmieren-mit-python.html) [rogrammieren-mit-python.html\)](https://informatik.bildung-rp.de/fortbildung/fortbildungsmaterial/programmieren-mit-python.html). Bildungsserver Rheinland-Pfalz
- 71. Man vergleiche z. B. *[Programmieren supereasy Einfacher Einstieg in Scratch und Python](https://www.dorlingkindersley.de/buch/carol-vorderman-jon-woodcock-programmieren-supereasy-9783831039616)*. [\(https://www.dorlingkindersley.de/buch/carol-vorderman-jon-woodcock-programmieren-supe](https://www.dorlingkindersley.de/buch/carol-vorderman-jon-woodcock-programmieren-supereasy-9783831039616) [reasy-9783831039616\)](https://www.dorlingkindersley.de/buch/carol-vorderman-jon-woodcock-programmieren-supereasy-9783831039616) von Carol Vorderman und Jon Woodcock, Dorling Kindersley Verlag, oder [Python 4 Kids \(http://python4kids.net/\)](http://python4kids.net/) von Gregor Lingl, Mitp Verlag
- 72. OLPC-[Wiki](https://de.wikipedia.org/wiki/Wiki): "[Python für den 100-Dollar-Laptop \(http://wiki.laptop.org/go/Python\)](http://wiki.laptop.org/go/Python)"
- 73. Karin Zühlke: *[Erstmals »Live on stage«: Farnell zeigt den Raspberry Pi Nachwuchs.](https://www.elektroniknet.de/markt-technik/distribution/farnell-zeigt-den-raspberry-pi-nachwuchs-95026.html)* (https:// [www.elektroniknet.de/markt-technik/distribution/farnell-zeigt-den-raspberry-pi-nachwuchs-95](https://www.elektroniknet.de/markt-technik/distribution/farnell-zeigt-den-raspberry-pi-nachwuchs-95026.html) [026.html\)](https://www.elektroniknet.de/markt-technik/distribution/farnell-zeigt-den-raspberry-pi-nachwuchs-95026.html) (englisch).
- 74. *[Computer Science Circles | 01000011 01010011 01000011.](https://cscircles.cemc.uwaterloo.ca/de/)* (https://cscircles.cemc.uwaterlo [o.ca/de/\)](https://cscircles.cemc.uwaterloo.ca/de/) Abgerufen am 19. November 2024 (deutsch).

- 75. [Flyer TigerJython Programmierkonzepte mit Python \(https://web.archive.org/web/2021071](https://web.archive.org/web/20210712151743/https://www.tigerjython.ch/download/flyer.pdf) [2151743/https://www.tigerjython.ch/download/flyer.pdf\)](https://web.archive.org/web/20210712151743/https://www.tigerjython.ch/download/flyer.pdf) [\(Memento](https://de.wikipedia.org/wiki/Webarchivierung#Begrifflichkeiten) vom 12. Juli 2021 im *[Internet Archive](https://de.wikipedia.org/wiki/Internet_Archive)*) (PDF; 468 kB) Pädagogischen Hochschule Bern
- 76. *[Jupyter, Mathematica, and the Future of the Research Paper.](https://paulromer.net/jupyter-mathematica-and-the-future-of-the-research-paper/)* (https://paulromer.net/jupyter[mathematica-and-the-future-of-the-research-paper/\)](https://paulromer.net/jupyter-mathematica-and-the-future-of-the-research-paper/) paulromer.net, 13. April 2018, abgerufen am 12. Dezember 2019 (englisch).
- 77. Benjamin Peterson: *[Python Insider: Python 2.7.18, the last release of Python 2.](https://pythoninsider.blogspot.com/2020/04/python-2718-last-release-of-python-2.html)* (https://pyth [oninsider.blogspot.com/2020/04/python-2718-last-release-of-python-2.html\)](https://pythoninsider.blogspot.com/2020/04/python-2718-last-release-of-python-2.html) In: *Python Insider.* 20. April 2020, abgerufen am 12. Juli 2022 (englisch).
- 78. Silke Hahn: *[Programmiersprachen: Lang lebe Python 3 finales Release von Python 2.](https://www.heise.de/developer/meldung/Lang-lebe-Python-3-Finales-Release-besiegelt-End-of-Life-fuer-Python-2-4706247.html)* (htt [ps://www.heise.de/developer/meldung/Lang-lebe-Python-3-Finales-Release-besiegelt-End-o](https://www.heise.de/developer/meldung/Lang-lebe-Python-3-Finales-Release-besiegelt-End-of-Life-fuer-Python-2-4706247.html) [f-Life-fuer-Python-2-4706247.html\)](https://www.heise.de/developer/meldung/Lang-lebe-Python-3-Finales-Release-besiegelt-End-of-Life-fuer-Python-2-4706247.html) In: *heise online.* 21. April 2020, abgerufen am 12. Juli 2022.
- 79. *[Python Software Foundation: Press Release 20-Dec-2019.](https://www.python.org/psf/press-release/pr20191220/)* (https://www.python.org/psf/pres [s-release/pr20191220/\)](https://www.python.org/psf/press-release/pr20191220/) Abgerufen am 12. Juli 2022 (englisch).
- 80. *Golem.de: IT-News für Profis.* [\(https://www.golem.de/sonstiges/zustimmung/auswahl.html?fr](https://www.golem.de/sonstiges/zustimmung/auswahl.html?from=https://www.golem.de/news/programmiersprache-python-2-7-bekommt-letztes-release-im-april-2020-1912-145785.html) [om=https://www.golem.de/news/programmiersprache-python-2-7-bekommt-letztes-release-i](https://www.golem.de/sonstiges/zustimmung/auswahl.html?from=https://www.golem.de/news/programmiersprache-python-2-7-bekommt-letztes-release-im-april-2020-1912-145785.html) [m-april-2020-1912-145785.html\)](https://www.golem.de/sonstiges/zustimmung/auswahl.html?from=https://www.golem.de/news/programmiersprache-python-2-7-bekommt-letztes-release-im-april-2020-1912-145785.html) Abgerufen am 12. Juli 2022.
- 81. *[Porting Python 2 Code to Python 3 Python 3.7.13 documentation.](https://docs.python.org/3.7/howto/pyporting.html)* (https://docs.python.or [g/3.7/howto/pyporting.html\)](https://docs.python.org/3.7/howto/pyporting.html) Abgerufen am 12. Juli 2022.
- 82. *[The Conservative Python 3 Porting Guide Conservative Python 3 Porting Guide 1.0](https://portingguide.readthedocs.io/en/latest/) documentation.* [\(https://portingguide.readthedocs.io/en/latest/\)](https://portingguide.readthedocs.io/en/latest/) Abgerufen am 12. Juli 2022.
- 83. Lennart Regebro: *[Supporting Python 3 Supporting Python 3: An in-depth guide.](http://python3porting.com/bookindex.html)* (http://pyt [hon3porting.com/bookindex.html\)](http://python3porting.com/bookindex.html) Abgerufen am 12. Juli 2022 (englisch).
- 84. *[25.4. 2to3 Automated Python 2 to 3 code translation Python 2.7.18 documentation.](https://docs.python.org/2/library/2to3.html)* (htt [ps://docs.python.org/2/library/2to3.html\)](https://docs.python.org/2/library/2to3.html) Abgerufen am 12. Juli 2022.
- 85. six: [pypi.python.org \(https://pypi.python.org/pypi/six/\)](https://pypi.python.org/pypi/six/) und [Archivierte Kopie \(https://web.arch](https://web.archive.org/web/20190108200827/https://pythonhosted.org/six/) [ive.org/web/20190108200827/https://pythonhosted.org/six/\)](https://web.archive.org/web/20190108200827/https://pythonhosted.org/six/) ([Memento](https://de.wikipedia.org/wiki/Webarchivierung#Begrifflichkeiten) vom 8. Januar 2019 im *[Internet Archive](https://de.wikipedia.org/wiki/Internet_Archive)*)
- 86. *[Python-Modernize modernize 0.6.1 documentation.](https://python-modernize.readthedocs.io/en/latest/)* (https://python-modernize.readthedo [cs.io/en/latest/\)](https://python-modernize.readthedocs.io/en/latest/) Abgerufen am 12. Juli 2022.
- 87. *[Easy, clean, reliable Python 2/3 compatibility Python-Future documentation.](https://python-future.org/)* (https://pytho [n-future.org/\)](https://python-future.org/) Abgerufen am 12. Juli 2022.
- 88. Victor Stinner: *[sixer: Add Python 3 support to Python 2 applications using the six module.](https://github.com/vstinner/sixer)* (ht [tps://github.com/vstinner/sixer\)](https://github.com/vstinner/sixer) Abgerufen am 12. Juli 2022.
- 89. limodou: *2to6.* [\(https://github.com/limodou/2to6\)](https://github.com/limodou/2to6) 25. Juni 2019, abgerufen am 12. Juli 2022.
- 90. *A. M. Kuchling.* [\(https://www.oreilly.com/pub/au/3082\)](https://www.oreilly.com/pub/au/3082) Abgerufen am 1. September 2020 (englisch).
- 91. [amk.ca \(https://web.archive.org/web/20031002184114/http://www.amk.ca/python/writing/war](https://web.archive.org/web/20031002184114/http://www.amk.ca/python/writing/warts.html) [ts.html\)](https://web.archive.org/web/20031002184114/http://www.amk.ca/python/writing/warts.html) ([Memento](https://de.wikipedia.org/wiki/Webarchivierung#Begrifflichkeiten) vom 2. Oktober 2003 im *[Internet Archive](https://de.wikipedia.org/wiki/Internet_Archive)*)
- 92. Guido van Rossum: [Why explicit self has to stay \(https://neopythonic.blogspot.com/2008/10/](https://neopythonic.blogspot.com/2008/10/why-explicit-self-has-to-stay.html) [why-explicit-self-has-to-stay.html\)](https://neopythonic.blogspot.com/2008/10/why-explicit-self-has-to-stay.html)
- 93. Tim Peters: *The Zen of Python.* [\(https://legacy.python.org/dev/peps/pep-0020/\)](https://legacy.python.org/dev/peps/pep-0020/) Python Software Foundation, 19. August 2004, abgerufen am 12. August 2014 (englisch).
- 94. *PEP 3135 New Super.* [\(https://www.python.org/dev/peps/pep-3135/\)](https://www.python.org/dev/peps/pep-3135/) In: *Python.org.* (englisch).
- 95. heise online: *[Python 3.13: Endlich effizienteres Multithreading ohne Global Interpreter Lock.](https://www.heise.de/news/Python-3-13-Endlich-effizienteres-Multithreading-ohne-Global-Interpreter-Lock-9655663.html)* [\(https://www.heise.de/news/Python-3-13-Endlich-effizienteres-Multithreading-ohne-Global-In](https://www.heise.de/news/Python-3-13-Endlich-effizienteres-Multithreading-ohne-Global-Interpreter-Lock-9655663.html) [terpreter-Lock-9655663.html\)](https://www.heise.de/news/Python-3-13-Endlich-effizienteres-Multithreading-ohne-Global-Interpreter-Lock-9655663.html) 15. März 2024, abgerufen am 21. Mai 2024.

- 96. *[Library and Extension FAQ Python 3.7.0 documentation.](https://www.python.org/doc/faq/library/#can-t-we-get-rid-of-the-global-interpreter-lock)* (https://www.python.org/doc/faq/ [library/#can-t-we-get-rid-of-the-global-interpreter-lock\)](https://www.python.org/doc/faq/library/#can-t-we-get-rid-of-the-global-interpreter-lock) In: *Python.org.* (englisch).
- 97. Guido van van Rossum: *It isn't Easy to Remove the GIL.* [\(https://www.artima.com/weblogs/v](https://www.artima.com/weblogs/viewpost.jsp?thread=214235) [iewpost.jsp?thread=214235\)](https://www.artima.com/weblogs/viewpost.jsp?thread=214235) In: *Artima.com.* (englisch).
- 98. *Python–C.* [\(https://web.archive.org/web/20151226032243/http://benchmarksgame.alioth.de](https://web.archive.org/web/20151226032243/http://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=gpp) [bian.org/u64q/compare.php?lang=python3&lang2=gpp\)](https://web.archive.org/web/20151226032243/http://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=gpp) Archiviert vom [Original \(https://redir](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dgpp) [ecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2F](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dgpp) [compare.php%3Flang%3Dpython3%26lang2%3Dgpp\)](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dgpp) am 26. Dezember 2015; abgerufen am 25. Dezember 2015 (englisch).
- 99. *Python–Perl.* [\(https://web.archive.org/web/20151226032244/http://benchmarksgame.alioth.d](https://web.archive.org/web/20151226032244/http://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=perl) [ebian.org/u64q/compare.php?lang=python3&lang2=perl\)](https://web.archive.org/web/20151226032244/http://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=perl) Archiviert vom [Original \(https://redi](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dperl) [recter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2F](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dperl) [compare.php%3Flang%3Dpython3%26lang2%3Dperl\)](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dperl) am 26. Dezember 2015; abgerufen am 25. Dezember 2015 (englisch).
- 100. *Benchmark-Vergleich Python–PHP.* [\(https://web.archive.org/web/20151226030041/http://be](https://web.archive.org/web/20151226030041/http://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=php) [nchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=php\)](https://web.archive.org/web/20151226030041/http://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=php) Archiviert vom [Original \(https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dphp) [debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dphp\)](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Dphp) am 26. Dezember 2015; abgerufen am 25. Dezember 2015 (englisch).
- 101. *Benchmark-Vergleich Python–Dart.* [\(https://web.archive.org/web/20151226024423/http://be](https://web.archive.org/web/20151226024423/http://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=dart) [nchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=dart\)](https://web.archive.org/web/20151226024423/http://benchmarksgame.alioth.debian.org/u64q/compare.php?lang=python3&lang2=dart) Archiviert vom [Original \(https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Ddart) [debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Ddart\)](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fcompare.php%3Flang%3Dpython3%26lang2%3Ddart) am 26. Dezember 2015; abgerufen am 25. Dezember 2015 (englisch).
- 102. *Benchmark-Vergleich Python–Ruby.* [\(https://web.archive.org/web/20151226032247/http://be](https://web.archive.org/web/20151226032247/http://benchmarksgame.alioth.debian.org/u64q/ruby.html) [nchmarksgame.alioth.debian.org/u64q/ruby.html\)](https://web.archive.org/web/20151226032247/http://benchmarksgame.alioth.debian.org/u64q/ruby.html) Archiviert vom [Original \(https://redirecter.to](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fruby.html) [olforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fruby.ht](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fruby.html) [ml\)](https://redirecter.toolforge.org/?url=http%3A%2F%2Fbenchmarksgame.alioth.debian.org%2Fu64q%2Fruby.html) am 26. Dezember 2015; abgerufen am 25. Dezember 2015 (englisch).
- 103. *Python Culture.* [\(https://web.archive.org/web/20091228092458/http://www.etsimo.uniovi.es/](https://web.archive.org/web/20091228092458/http://www.etsimo.uniovi.es/python/dev/culture/) [python/dev/culture/\)](https://web.archive.org/web/20091228092458/http://www.etsimo.uniovi.es/python/dev/culture/) Archiviert vom [Original \(https://redirecter.toolforge.org/?url=http%3A%2](https://redirecter.toolforge.org/?url=http%3A%2F%2Fwww.etsimo.uniovi.es%2Fpython%2Fdev%2Fculture%2F) [F%2Fwww.etsimo.uniovi.es%2Fpython%2Fdev%2Fculture%2F\)](https://redirecter.toolforge.org/?url=http%3A%2F%2Fwww.etsimo.uniovi.es%2Fpython%2Fdev%2Fculture%2F) am 28. Dezember 2009; abgerufen am 23. Dezember 2009 (englisch).
- 104. *[Python Patterns An Optimization Anecdote.](https://www.python.org/doc/essays/list2str/)* (https://www.python.org/doc/essays/list2str/) In: *Python.org.* (englisch).

Normdaten (Sachbegriff): [GND](https://de.wikipedia.org/wiki/Gemeinsame_Normdatei): [4434275-5](https://d-nb.info/gnd/4434275-5) | [LCCN](https://de.wikipedia.org/wiki/Library_of_Congress_Control_Number): [sh96008834](https://id.loc.gov/authorities/sh96008834)

Abgerufen von "[https://de.wikipedia.org/w/index.php?title=Python\\_\(Programmiersprache\)&oldid=271548647](https://de.wikipedia.org/w/index.php?title=Python_(Programmiersprache)&oldid=271548647)"