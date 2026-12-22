---
nr: 16
slug: requirements-engineering-fuer-ki-agenten
rubric: unternehmen
title: Requirements Engineering für KI-Agenten
description: Sobald KI zu handeln beginnt, wird sauberes Requirements Engineering wichtiger. Was ich darüber an einem IREB-Meetup erzählt habe und wie ich es selbst umsetze.
date: 2026-06-12
release: 2026-12-25
sources: 2026-06-12 7471132329772703745, 2026-05-11 7459479319690567680
---

Sobald KI-Agenten anfangen zu planen, zu entscheiden und auszuführen, wird «bau einfach etwas Schlaues» zu einer sehr teuren Anforderung.

Requirements Engineering ist deshalb gerade das, was man im Zeitalter der Agenten auf keinen Fall überspringen sollte, auch wenn die Versuchung gross ist, zu denken, die KI werde es schon herausfinden.

## Von KI, die antwortet, zu KI, die handelt

Im Juni 2026 durfte ich am Meetup der IREB Local Community Switzerland in Zürich über Requirements Engineering im Zeitalter von Agentic AI sprechen. Die Kernthese meines Vortrags war eine Verschiebung in drei Stufen:

- Chat-Modelle beantworten Fragen.
- Workflows führen vordefinierte Schritte aus.
- Agenten verfolgen Ziele, nutzen Werkzeuge und treffen Entscheidungen.

![Von KI, die antwortet, zu KI, die handelt](stufen "Je mehr Autonomie, desto wichtiger die Anforderungen.")

Je mehr Autonomie wir einem KI-System geben, desto weniger hängt der Erfolg am perfekten Prompt. Er hängt daran, dass wir sauber definieren:

- klare Ziele
- den Kontext, in dem gearbeitet wird
- Grenzen und Rahmenbedingungen
- die verfügbaren Werkzeuge
- Erfolgskriterien, an denen sich das Ergebnis messen lässt

Kurz gesagt: Prompt Engineering optimiert die nächste Antwort. Requirements Engineering definiert das gewünschte Ergebnis.

## Warum das gerade bei Agenten zählt

Bei einem Chatbot merkst du sofort, wenn die Antwort nicht passt, und fragst nach. Ein Agent arbeitet dagegen eine Weile selbstständig. Er zerlegt die Aufgabe, ruft Werkzeuge auf, trifft Zwischenentscheidungen. Eine unklare Anforderung wird so über viele Schritte hinweg weitergetragen, und am Ende steht ein Ergebnis, das technisch sauber ist und trotzdem am Ziel vorbeigeht.

Dazu kommt das Thema Grenzen. Ein Agent, der Mails senden, Daten löschen oder Geld ausgeben kann, braucht ausdrücklich formulierte Regeln, was er ohne Rückfrage tun darf und was nicht. Im Requirements Engineering kennen wir das als nichtfunktionale Anforderungen und Rahmenbedingungen. Bei Agenten werden sie zur Sicherheitsfrage. Mehr dazu im Artikel über [Connectors und Sicherheit](/blog/connectors-und-sicherheit/).

## Wie ich es bei mir selbst umsetze

In meinen eigenen Projekten arbeite ich bewusst mit dieser Denkweise. Für alles, was ich mit Agenten entwickle, gilt bei mir: Die Spezifikation kommt vor dem Code. Man nennt das Spec-driven Development.

Konkret heisst das:

1. Bevor der Agent eine Zeile Code schreibt, gibt es eine Spezifikation: Ziel, externes Verhalten, Abgrenzung.
2. Anforderungen schreibe ich gern in der Form «WENN eine Bedingung eintritt, SOLL das System dieses Verhalten zeigen». Diese sogenannte EARS-Notation ist eindeutig und für Menschen wie Agenten gut lesbar.
3. Akzeptanzkriterien folgen dem Muster Gegeben, Wenn, Dann. Damit lässt sich ein Ergebnis prüfen, statt darüber zu diskutieren.
4. Jede Spezifikation hat einen Abschnitt mit Grenzen in drei Stufen: was der Agent immer ohne Rückfrage tun soll, wofür er zuerst fragen muss, und was er nie tun darf.

![Grenzen in drei Stufen für einen KI-Agenten](grenzen "Immer, zuerst fragen, nie: die Leitplanke für jede Spezifikation.")

Auch dieser Blog ist so entstanden. Bevor die erste Seite gebaut wurde, stand eine Spezifikation mit Anforderungen, Testvorgaben und genau solchen Grenzen, zum Beispiel, dass nichts ohne meine Freigabe auf die Live-Domain geht.

Das kostet am Anfang etwas Zeit. Später spart es deutlich mehr, weil der Agent viel seltener in eine Richtung läuft, die ich nicht wollte. Und wenn doch, ist klar, ob die Spezifikation falsch war oder die Umsetzung.

## Wird Requirements Engineering wichtiger oder automatisiert?

Diese Frage habe ich nach dem Meetup auch auf LinkedIn gestellt. Meine Einschätzung: beides. Agenten können beim Erheben und Formulieren von Anforderungen enorm helfen, etwa indem sie Interviews auswerten, Widersprüche finden oder Akzeptanzkriterien vorschlagen. Die Entscheidung, was ein System tun soll und was nicht, bleibt aber bei Menschen. Und je mehr Agenten selbstständig umsetzen, desto mehr Gewicht bekommt genau diese Entscheidung.

Wie siehst du es: Macht Agentic AI das Requirements Engineering wichtiger, oder automatisiert sie Teile davon weg?
