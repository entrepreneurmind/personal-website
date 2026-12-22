---
nr: 2
slug: regeln-und-fakten-wie-mein-agent-kontext-sortiert
rubric: agentos
title: Regeln und Fakten: wie mein Agent Kontext sortiert
description: Zwei Dateitypen, drei Ebenen und ein Ordner für Nachschlagematerial. So halte ich den Kontext für meine KI-Agenten scharf und günstig.
date: 2026-09-09
release: 2026-12-27
sources: 2026-08-26 7498264475754500096, 2026-08-21 7496442234288967681, 2026-09-09 7503342714508230657
---

Mein ganzes Agenten-Setup läuft auf zwei Arten von Dateien. Die eine hält Regeln, die andere hält Fakten. Das klingt banal, und ich habe trotzdem eine Weile gebraucht, bis ich es ernst genommen habe.

In diesem Artikel geht es darum, wie ich Kontext für meine KI-Agenten sortiere: welche Datei was enthält, warum es Ebenen gibt und wofür ein eigener Ordner mit Nachschlagematerial gut ist. Wer noch nicht weiss, was mein AgentOS ist, liest am besten zuerst [den Einstieg dazu](/blog/agentos-ordner-mit-textdateien/).

## Regelwerk und Gedächtnis

Das Regelwerk beschreibt, wie ich Dinge erledigt haben will. Zum Beispiel: Schreib in Schweizer Rechtschreibung. Gib mir eine klare Empfehlung, keine drei Optionen. Frag nach, bevor du Geld ausgibst. Diese Datei ändert sich selten.

Das Gedächtnis beschreibt, was gerade wahr ist. Wer welche Rolle hat, was entschieden wurde und warum, in welchem Stand ein Projekt ist. Diese Datei ändert sich ständig.

![Regelwerk und Gedächtnis im Vergleich](regeln-fakten "Zwei Dateitypen mit unterschiedlicher Aufgabe und unterschiedlichem Tempo.")

Um etwas Neues einzusortieren, stelle ich zwei Fragen:

1. Schreibt es ein Verhalten vor? Wörter wie «immer», «nie» oder «bevor du X machst, mach Y» sind das Zeichen. Dann gehört es ins Regelwerk.
2. Beschreibt es etwas, das nächsten Monat anders sein könnte? Dann gehört es ins Gedächtnis.

Warum ist mir die Trennung so wichtig? Wer beides mischt, bekommt mit der Zeit einen Sumpf aus Custom Instructions, den niemand mehr pflegt. Ich habe das bei mir selbst erlebt und sehe es oft, wenn mir jemand seine Prompts zeigt. Regeln sollen kurz und stabil bleiben. Fakten sollen wachsen und korrigiert werden. Getrennt bleiben beide nützlich.

Bei mir hat jede dieser Dateien inzwischen auch eine Obergrenze. Ein Regelwerk darf höchstens 200 Zeilen lang sein. Wird es länger, wandert das Detail in eine eigene Datei, und das Regelwerk verweist nur noch darauf.

## Ebenen: warum das Setup überhaupt skaliert

Die zweite Entscheidung, die mein Setup wachsen liess, waren Ebenen. Es gibt drei.

Ebene 0 ist das Erdgeschoss. Dort liegen die Regeln, die immer gelten, das Gedächtnis, das alles überspannt, und die Skills, die ich überall nutze.

Ebene 1 sind die Workstations, eine pro Lebensbereich: Content, Entwicklung, Beratung, Finanzen, Gesundheit und so weiter. Jede hat ihre eigenen Regeln, ihr eigenes Gedächtnis und ihre eigene Aufgabenliste.

Ebene 2 sind Projekte. Wenn ein Thema innerhalb einer Workstation eigene Kontakte, Fristen und einen eigenen Umfang bekommt, erhält es einen eigenen Ordner, gebaut wie eine Workstation.

![Die drei Ebenen meines AgentOS](ebenen "Auf jeder Ebene dasselbe Skelett: Regeln, Gedächtnis, Aufgaben, Ressourcen, Skills.")

Auf jeder Ebene steckt dasselbe Skelett: Regeln, Gedächtnis, Aufgaben, Ressourcen, Skills. Das bringt mir zwei Dinge.

Erstens lädt der Agent nie alles. Er lädt die Ebene, zu der die Aufgabe gehört. Schreibe ich einen LinkedIn-Post, braucht er nichts über meine Steuererklärung zu wissen. Das hält den Kontext scharf und die Kosten tief, weil weniger Text pro Anfrage durch das Modell muss.

Zweitens ist ein neuer Lebensbereich nur ein kopiertes Skelett. Nach etwa einer Viertelstunde läuft er.

## Eine Regel, die ich mir selbst auferlegen musste

Ein Fakt lebt auf genau einer Ebene. Überall sonst steht nur ein Verweis darauf.

Das habe ich auf die harte Tour gelernt. Sobald ich ein Detail zwei Ebenen weiter oben noch einmal notiert hatte, begannen die beiden Kopien auseinanderzulaufen. Änderte sich etwas, zog ich nur eine Kopie nach, und der Agent nahm mal die alte, mal die neue Fassung.

Meine Faustregel heute: Ein Fakt gehört auf die tiefste Ebene, auf der er vollständig stimmt. Was nur ein Projekt betrifft, steht im Projekt. Was für alle Projekte einer Workstation gilt, steht in der Workstation. Was quer durch alles geht, steht ganz oben.

## Der Ordner, den ich am meisten unterschätzt habe

Jede Ebene hat zusätzlich einen Ordner für Ressourcen. Darin liegt Nachschlagematerial, das der Agent nur liest, wenn ein bestimmter Auslöser greift.

Bei mir liegen dort zum Beispiel:

- meine Voice Principles, damit alles, was in meinem Namen geschrieben wird, auch nach mir klingt
- Design Systems, damit eine Präsentation in der richtigen Marke herauskommt, ohne dass ich es jedes Mal sage
- Quellmaterial wie Transkripte, Exporte und Analysen
- Methodendokumente für Arbeit, die ich auf eine bestimmte Art erledigt haben will

Die wichtigere Hälfte ist der Auslöser. Neben jeder Ressource steht eine Zeile, wann sie zu lesen ist: «Vor jedem Text in meinem Namen.» «Bevor eine Präsentation gebaut wird.» Standardmässig wird nichts geladen.

Eine zweite Regel kam erst viel später dazu: Eingaben und Ergebnisse liegen in getrennten Ordnern. Quellmaterial auf der einen Seite, erzeugte Dateien auf der anderen. Was durch eine neuere Fassung ersetzt wird, wandert in ein Archiv und wird nicht überschrieben.

Das wirkt wie Hausarbeit. Es ist aber auch genau das, was verhindert, dass der Agent selbstsicher aus einer Datei zitiert, die ich vor drei Wochen ersetzt habe.

## Was ich daraus mitnehme

Wenn ich das Ganze auf einen Gedanken herunterbreche: Kontext ist nur dann wertvoll, wenn er sortiert ist. Ein riesiger Prompt mit allem drin fühlt sich gründlich an, macht den Agenten aber langsamer, teurer und unzuverlässiger.

Du musst dafür kein komplettes System bauen. Fang mit zwei Dateien an, eine für Regeln, eine für Fakten, und frag dich bei jedem neuen Eintrag, in welche er gehört. Die Ebenen kommen von selbst, sobald eine Datei zu lang wird.

Mich interessiert, wie du es heute machst: Trennst du die Regeln deiner KI von ihren Fakten, oder steckt alles in einem langen Prompt?
