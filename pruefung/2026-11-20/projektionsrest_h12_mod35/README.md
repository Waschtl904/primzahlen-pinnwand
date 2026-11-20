# Projektionsrest modulo 35: unveränderter Entwurf zur Gegenprüfung

Bereitgestellt am 20. November 2026. Status: **TESTPLAN_BUDGET_OFFEN**.

Einstieg: [Originalbericht TESTFESTLEGUNG.md](TESTFESTLEGUNG.md).

Dieser Ordner stellt die neun Originaldateien des vorhandenen Testentwurfs entpackt und bytegleich bereit. Diese README ist ein separater Bereitstellungshinweis; sie gehört nicht zum Originalarchiv. Die Angaben des Originalberichts über bis dahin ausgeführte Arbeiten, einschließlich „keine GitHub-Schreibaktion“, beziehen sich auf dessen Erstellungsstand.

## Umfang und offene Voraussetzung

Gegenstand ist ein festgelegter Hauptfamilienkern für Abstand 12, größere Seite und die lokale Maske modulo 35. Die Bereitstellung ist keine unabhängige mathematische Abnahme. Es fehlen weiterhin eine wissenschaftlich begründete Toleranz sowie ein festgelegtes Intervall. Die historische Zahl 0,02 ist kein Projektionsrestbudget. Ein Transport in ein Fehlerbudget der vollständigen Paarvorhersage ist nicht nachgewiesen.

Keine neue Primzahlzählung, Intervallwahl, Toleranzfestlegung oder Forschungsrechnung wurde für diese Bereitstellung ausgeführt. Die abgeschlossene Q=5-Gegenprüfung bleibt unverändert.

## Entscheidungsbedingungen lesbar wiedergegeben

Die Tabelle in Abschnitt 5 des unveränderten Originalberichts enthält unmaskierte Betragsstriche, die Markdown als Spaltentrenner auslegen kann. Hier stehen dieselben konservativen Vorabregeln außerhalb einer Tabelle. Voraussetzung ist eine sichere Einschließung des exakten normierten Werts:

$$
\lvert d_*-d\rvert\le u,\qquad u\ge0,\qquad\varepsilon>0.
$$

**Hinreichend klein:**

$$
\lvert d\rvert+u<\varepsilon.
$$

**Sichere Toleranzüberschreitung:**

$$
\lvert d\rvert-u>\varepsilon.
$$

**Unentschieden:** sonst; der Originalentwurf behandelt insbesondere Grenzberührung konservativ als unentschieden. Dies legt keine numerische Toleranz fest.

Eine vollständige Zählung eines festen Intervalls bestimmt einen deterministischen Wert. Blockstreuung beschreibt örtliche Veränderlichkeit und ist ohne zusätzliche Annahmen kein statistischer Fehlerbalken dieses Gesamtwerts. Eine sichere Einschließung muss Zählvollständigkeit, Kernberechnung, Summation und Normierung umfassen.

## Dateien und Herkunft

- [Manifest des Originalarchivs](MANIFEST.json)
- [Quellenbindungen](prepared/SOURCE_BINDINGS.json) und [gespeicherte Quelltexte](source_payload.json)
- [Vorbereitungsskript](build_kernel.py)
- [Kerndefinition](prepared/KERNEL.json), [6.222 Muster](prepared/KERNEL_6222.csv) und [Walsh-Koeffizienten](prepared/KERNEL_WALSH.csv)
- [Lokale Maske, Projektion und Rest](prepared/LOCAL_35.csv)

Originalarchiv: `Projektionsrest-Testentwurf-h12-mod35-2026-11-20.zip`.

Größe: **241529 Byte**.

SHA256 des unveränderten Archivs:

```text
02e5cb6d8db13ff7e200da8c5890fdfc1c2b64d0710edbe07b1d4a42b2fcd940
```

SHA256 von `MANIFEST.json`:

```text
e552e367dd0f6bef1d4362b7c70d1b956a604e3a3f57fa0ddf1a53bce63ec0ea
```

Quell- und Branchbasis: `fcd85e56548d211fb8a9d517bf87a8ee7a1fd074` in `Waschtl904/primzahlen-pinnwand`. Die ZIP-CRC und die Übereinstimmung aller neun entpackten Dateien mit ihren ZIP-Membern wurden vor der Bereitstellung geprüft. Die Git-Blob-Identitäten werden bei der Veröffentlichung mit den lokalen Originalbytes abgeglichen.
