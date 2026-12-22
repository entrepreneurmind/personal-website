---
nr: 3
slug: skills-und-workflows
rubric: agentos
title: Skills und Workflows: der Moment, in dem mein Agent kein Chatpartner mehr war
description: Wie gespeicherte Abläufe aus einem Chatbot einen Mitarbeiter machen, wie ich mehrere davon zu einer Kette verbinde und wo ich bei Routinen noch nicht zufrieden bin.
date: 2026-09-16
release: 2026-12-28
sources: 2026-09-14 7505151130688225280, 2026-09-15 7505513408029638656, 2026-09-16 7505864338058993664
---

Es gab einen klaren Moment, in dem mein Agent aufgehört hat, ein Chatpartner zu sein. Das war, als ich angefangen habe, Skills zu schreiben.

Ein Skill ist ein gespeicherter Ablauf. Eine Textdatei, die genau beschreibt, wie eine wiederkehrende Aufgabe erledigt wird, Schritt für Schritt, inklusive der Prüfungen am Ende. Statt jedes Mal zu erklären, wie ich einen Post geschrieben haben will, gibt es dafür eine Datei. Der Agent liest sie und arbeitet sie ab.

In diesem Artikel beschreibe ich, wie ich Skills einsetze, wie daraus ganze Workflows werden und wo ich ehrlich gesagt noch auf einer Baustelle stehe.

![Skills, Workflows und Routinen im AgentOS](stufen "Drei Stufen: ein Skill erledigt eine Aufgabe, ein Workflow verkettet mehrere, eine Routine startet zu einer festen Zeit.")

## Was ein Skill bei mir ist

Ich habe Skills für das Schreiben von Posts, für die Prüfung gegen meine Voice-Regeln, für die Vorbereitung von Shownotes im Podcast, für das Aktualisieren meines Lebenslaufs und für den Abschluss einer Arbeitssession. Jeder davon ist eine Markdown-Datei mit Auslöser, Ablauf und einer Liste, was am Ende geprüft wird.

Wo ein Skill liegt, entscheidet, wer ihn nutzen darf. Ganz oben liegen die globalen Skills, die überall gelten: Session Start, Session Audit, Weekly Review und der Skill, der neue Skills anlegt. Alles andere liegt in der Workstation oder im Projekt, zu dem es gehört. Ein Skill für Shownotes hat nichts in der Nähe meiner Finanzen verloren.

Zwei Regeln musste ich nachträglich einführen, weil es sonst unordentlich wurde.

Die erste: Skills werden nie automatisch geladen, nur wenn sie aufgerufen werden. Sonst füllt sich der Kontext mit Anleitungen für Arbeit, die gerade gar nicht stattfindet.

Die zweite habe ich auf die harte Tour gelernt: Ein Skill gilt erst als ausgeführt, wenn seine Datei in dieser Session tatsächlich gelesen wurde. Sich ungefähr zu erinnern, was drinstand, zählt nicht. Genau dort sind mir Prüfschritte durchgerutscht, weil der Agent eine Checkliste «aus dem Gedächtnis» abgearbeitet und dabei Punkte vergessen hat.

## Wie ich auf neue Skills komme

Meine einfachste Frage dafür: Welche Aufgabe erkläre ich meiner KI immer wieder? Das ist der erste Skill.

Bei mir waren es zuerst die LinkedIn-Posts. Ich habe immer wieder dieselben Korrekturen gemacht, also habe ich sie aufgeschrieben. Heute gibt es dafür eine eigene Datei mit gelernten Mustern, und jeder Entwurf läuft zusätzlich durch ein kleines Prüfskript, das verbotene Formulierungen hart blockiert.

Ein Skill muss nicht perfekt sein, wenn er entsteht. Er wird besser, jedes Mal wenn ich etwas korrigiere und die Korrektur zurück in die Datei fliesst.

## Der echte Test: ein Workflow über viele Werkzeuge

Ein einzelner Skill spart Erklärarbeit. Richtig interessant wird es, wenn ein Ablauf mehrere Werkzeuge berührt. Mein bestes Beispiel kommt aus meinem Podcast, der Nachbearbeitung einer Folge. Die hat früher einen ganzen Abend gefressen.

Heute steuert ein Skill die ganze Kette:

1. Transkript von der Aufnahmeplattform holen.
2. Titelvorschläge und die Episodenbeschreibung in unserem etablierten Format erzeugen.
3. Den LinkedIn-Post zur Folge entwerfen.
4. Diesen Post durch meinen Voice-Check schicken.
5. Alles an die Karte im Produktionsboard hängen und die Checkliste abhaken.

![Nachbearbeitung einer Podcastfolge als Workflow mit Freigaben](podcast-kette "Fünf Schritte, drei davon warten auf meine Freigabe (pinker Punkt).")

Der übergeordnete Skill, ich nenne ihn Orchestrator, hat keine eigene Logik. Er ruft nur die kleinen Skills auf, die es vorher schon gab, und reicht die Ergebnisse weiter.

Das würde ich jedem unterstreichen, der etwas Ähnliches baut. Jeder Schritt war für sich schon ein funktionierender Skill, und sie zu verketten hat fast nichts gekostet. Wer mit dem grossen Workflow anfängt, baut ein Monster, das an zehn Stellen gleichzeitig kaputtgehen kann.

An drei Stellen hält die Kette an und wartet auf mich. Alles, was öffentlich wird oder in jemandes Posteingang landet, braucht mein Okay. Das Ziel war immer, die mühsamen 80 Prozent herauszunehmen, und dieser Teil ist erledigt.

## Aufgaben und Routinen: die ehrliche Bilanz

Bleibt die Frage, ob das System auch von selbst arbeitet, ohne dass ich einen Chat öffne.

Aufgaben funktionieren gut. Jede Workstation hat ihre eigene Aufgabendatei. Ganz oben gibt es eine Eingangsdatei, in die ich roh hineinkippe, was mir einfällt, und der Agent sortiert es in den richtigen Bereich. Klartext, den ich lesen und der Agent bearbeiten kann.

Routinen sind die schwierigere Hälfte. Zwei laufen zuverlässig:

- Ein Weekly Review am Sonntag, das die Woche über alle Bereiche zusammenfasst und mir sagt, wo ich meinen Fokus hinlegen sollte.
- Eine wöchentliche Strukturprüfung, die das ganze Setup nach Abweichungen durchsucht, Mechanisches selbst korrigiert und alles markiert, was mein Urteil braucht.

Die Strukturprüfung hat mich überrascht. Ein System aus Dateien erodiert leise, eine Abkürzung nach der anderen: hier eine Datei ohne Eintrag im Index, dort eine Regel, die einer anderen widerspricht. Irgendetwas Geplantes muss das auffangen, weil ich es selbst nicht tue.

Was noch nicht funktioniert: Geplante Jobs sind weniger zuverlässig, als ich es mir wünsche, und sie laufen nur, wenn mein Rechner wach ist und die App offen. Ich habe einiges ausprobiert, damit Aufgaben auch unterwegs zuverlässig ausgeführt werden. Mehr dazu im Artikel über [Session Start und Audit](/blog/session-start-und-audit/).

Mein ehrlicher Stand nach mehreren Monaten: Die reaktive Hälfte meines Setups ist stark. Die proaktive Hälfte ist noch eine Baustelle.

## Wo du anfangen kannst

Wenn du selbst mit Skills starten willst, nimm eine Aufgabe, die du diese Woche mindestens zweimal erklärt hast. Schreib den Ablauf in eine Textdatei, mit einer kurzen Liste, was am Ende stimmen muss. Beim nächsten Mal gibst du dem Agenten nur noch die Datei.

Welcher wiederkehrende Ablauf in deiner Woche hat fünf Schritte und braucht null Nachdenken? Genau der ist ein guter Kandidat für deinen ersten Workflow.
