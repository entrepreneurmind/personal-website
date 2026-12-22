---
nr: 1
slug: agentos-ordner-mit-textdateien
rubric: agentos
title: Mein AgentOS ist ein Ordner mit Textdateien
description: Warum mein ganzes Setup für KI-Agenten aus Markdown-Dateien und Ordnern besteht, was mir das bringt und was es mich kostet.
date: 2026-10-13
release: 2026-12-29
sources: 2026-08-05 7490653235532218369, 2026-08-18 7495355088308305920, 2026-08-17 7495037218734936064, 2026-10-13 7515726954814160896
---

Wenn ich jemandem mein Agenten-Setup zeige, rechnen die meisten mit etwas Beeindruckenderem. Einer App, einem Dashboard, irgendeiner Plattform. Was sie dann sehen, ist ein Ordner. Darin liegen weitere Ordner und Textdateien im Markdown-Format, synchronisiert wie alles andere auf meinem Rechner.

Das ist mein AgentOS. Ich arbeite seit Mitte 2026 täglich damit, über mehrere grössere Umbauten hinweg, und es trägt mittlerweile einen guten Teil meiner Arbeit: Texte, Recherchen, Präsentationen, die Produktion meines Podcasts, kleine Software-Projekte. In diesem Artikel erkläre ich, warum ich mich so bewusst für etwas so Unspektakuläres entschieden habe.

## Das Problem, das ich lösen wollte

Wer regelmässig mit ChatGPT, Claude oder Copilot arbeitet, kennt das Muster. Der Agent vergisst, was du ihm letzte Woche erklärt hast. Jeder neue Chat beginnt bei null. Du erklärst deine Projekte, deine Kunden und deine Vorlieben wieder und wieder.

Am Ende machst du die Kontextarbeit selbst, jedes einzelne Mal. Genau dort bleiben die meisten Leute stecken, die ich in Workshops und Gesprächen treffe.

Mein Ziel war ein Setup, an das ich Arbeit abgeben kann wie an einen persönlichen Assistenten. Ein Assistent ist nur so gut wie das, was er über dich, deine Projekte und deine Regeln weiss. Also habe ich mich zuerst um den Kontext gekümmert und erst danach um Werkzeuge.

Die Grundidee habe ich mir bei Jeff Su abgeschaut, der mit einer ähnlichen Ordnerstruktur arbeitet. Ich habe sie auf meine Anforderungen übertragen und seither ziemlich weit ausgebaut.

![Aufbau meines AgentOS mit Ordnern, Textdateien und Modell](aufbau "Der Aufbau in drei Schichten: Ordner geben die Struktur vor, Textdateien halten den Kontext, das Modell liest nur, was die Aufgabe braucht.")

## Was in dem Ordner liegt

Ganz oben liegen zwei Dateien, die immer gelten: ein Regelwerk (wie ich Dinge erledigt haben will) und ein Gedächtnis (was gerade wahr ist). Darunter gibt es pro Lebensbereich einen eigenen Ordner, ich nenne sie Workstations: Content, Beratung, Entwicklung, Finanzen, Gesundheit und ein paar mehr. Jede Workstation hat wieder ihre eigenen Regeln, ihr eigenes Gedächtnis und ihre eigene Aufgabenliste.

Dazu kommen Skills, also gespeicherte Abläufe für Aufgaben, die sich wiederholen, und Ressourcen wie meine Schreibregeln oder mein Design System. Wie diese Ebenen zusammenspielen, beschreibe ich ausführlicher im Artikel über [Regeln und Fakten](/blog/regeln-und-fakten-wie-mein-agent-kontext-sortiert/), die Skills im Artikel über [Skills und Workflows](/blog/skills-und-workflows/).

Das Modell selbst, ob Claude, GPT oder ein anderes, liest zu Beginn einer Aufgabe genau den Teil des Ordners, der dazu gehört. Die Intelligenz sitzt im Modell, der Kontext in meinen Dateien.

## Warum gerade Textdateien

Die Schlichtheit ist der Grund, warum es funktioniert. Vier Punkte haben mich überzeugt:

- Text ist für jedes Modell lesbar, heute und auch in zwei Jahren.
- Ich kann jede Datei öffnen und sehe genau, was mein Agent über mich weiss.
- Wenn etwas falsch ist, korrigiere ich es in einem Texteditor. Ohne Support-Ticket und ohne auf ein Feature zu warten.
- Der Ordner synchronisiert und sichert sich wie jeder andere. Er gehört mir.

Die meisten eingebauten Gedächtnisfunktionen der grossen Anbieter sind eine Blackbox. Du siehst nie genau, was gespeichert wurde oder warum das Ding plötzlich anders antwortet als letzte Woche. In meinem Ordner kann ich es lesen, Zeile für Zeile, und löschen, was ich nicht will.

## Eine bewusste Wette auf offene Formate

Der gesamte Kontext liegt in offenen Dateien auf meinem eigenen Laufwerk. Das war eine bewusste Entscheidung, und sie hat zwei Seiten.

![Nutzen und Aufwand eines AgentOS in offenen Textdateien](bilanz "Was mir das offene Format bringt und was es mich kostet.")

Was sie mir bringt: Ich wechsle das Modell, sobald ein besseres auftaucht, und der Kontext bleibt. Dieselben Dateien lese ich heute mit Claude und mit Codex von OpenAI, dafür genügt eine kleine Verweisdatei. Ich sehe alles, was mein Agent weiss. Und ich ziehe um, wann ich will, in meinem eigenen Tempo.

Was sie kostet: Ich habe es gebaut, und ich halte es in Schuss. Niemand liefert mir ein Update. Manches, was eine eingebaute Funktion mit einem Klick erledigt, braucht bei mir eine Datei und eine Regel. Und es gibt eine echte Lernkurve, das ist nichts zum Herunterladen.

Würde ich heute anders entscheiden? Nein, trotz dieser Nachteile. Modelle und Plattformen werden sich schneller verändern, als irgendjemand von uns seine Arbeitsweise umziehen kann. Der Kontext, den ich aufgebaut habe, ist der Teil, der all das überleben soll.

## Was andere daraus gemacht haben

Ich habe das Setup in den letzten Monaten einigen Leuten gezeigt, und die Reaktion hat mich jedes Mal überrascht. Fast immer kam derselbe Satz: endlich löst das das Kontextproblem.

Am schönsten fand ich die Geschichte von Michael Mey aus der swissAI Community. Er hatte auf einem Panel noch gesagt, dass er sich keine Folien von einer KI bauen lässt. Kurz darauf, mit seinem eigenen AgentOS auf Basis meines Pakets, liess er sich am KI-Barcamp eine Stunde vor seinem Slot die Folien erstellen und hielt sie als PowerPoint-Karaoke. Er schrieb danach: «Yannik, dein Paket trägt.»

Für mich ist das der eigentliche Test. Ein Setup aus Ordnern und Text lässt sich weitergeben, kopieren und anpassen, ohne dass jemand eine Software installieren muss.

## Wo es noch hakt

Damit kein falscher Eindruck entsteht: Das System ist nicht fertig. Pflege kostet Zeit, gerade wenn Regeln über mehrere Ebenen verteilt sind und sich unbemerkt widersprechen. Wiederkehrende Abläufe, die ohne mich laufen sollen, sind noch der unzuverlässigste Teil (mehr dazu im Artikel über Skills und Workflows). Und jede neue Funktion der grossen Anbieter wirft die Frage auf, ob ich etwas selbst nachbaue, das es bald eingebaut gibt.

Trotzdem ist es das Beste, was ich bisher genutzt habe. Wenn morgen ein neues Modell erscheint, öffne ich es im selben Ordner und arbeite weiter.

Falls du dir ein eigenes Setup in diese Richtung bauen willst und nicht weisst, wo du anfangen sollst, schreib mir gern. Und wenn du schon eines hast, interessiert mich: Wo verliert dein Setup zuerst den Kontext?
