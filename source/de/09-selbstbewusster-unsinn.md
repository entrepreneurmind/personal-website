---
nr: 9
slug: selbstbewusster-unsinn
rubric: alltag
title: Selbstbewusster Unsinn ist das eigentliche Risiko von KI
description: KI erzeugt Antworten, die richtig klingen. Wer das Thema nicht kennt, kann sie nicht beurteilen. Warum Modelle bluffen und wie ich damit umgehe.
date: 2026-02-19
release: 2026-12-24
sources: 2026-02-19 7430140376021151744, 2025-09-18 7374317504636276736
---

Generative KI erzeugt nicht einfach Antworten. Sie erzeugt Antworten, die richtig klingen. Das ist keine Neuigkeit, und trotzdem unterschätzen es viele im Alltag.

Wenn du ein Thema nicht kennst, kannst du die Antwort nicht beurteilen. Dann nimmst du Unsinn als Wissen mit. Für mich ist das das eigentliche Risiko von KI, viel mehr als die Science-Fiction-Szenarien, über die gern geredet wird.

## Die Waschanlage

Anfang 2026 ging eine ChatGPT-Unterhaltung viral. Jemand fragte sinngemäss, ob er zur nahen Waschanlage laufen oder fahren solle. Die KI riet zum Laufen. Dass man das Auto für die Waschanlage braucht, fiel ihr nicht auf.

Für uns ist das offensichtlich, und genau darum war es lustig. Spannend wird es, wenn die Lücke nicht mehr offensichtlich ist.

Ein Entwickler sieht in KI-generiertem Code sofort, dass ein API-Schlüssel im Frontend offen liegt. Für ihn ist das offensichtlich. Für jemanden ohne Programmiererfahrung ist es unsichtbar, und der Code läuft ja.

KI funktioniert überall so. Fehlt dir das Fachwissen, fehlt dir der Filter. Und ohne Filter verwechselst du flüssige Sprache mit Wahrheit.

## Warum Modelle bluffen

Im September 2025 hat OpenAI ein Paper veröffentlicht, das erklärt, warum Sprachmodelle halluzinieren. Die Kernaussage hat mich damals überrascht: Das Problem ist zu einem guten Teil eine Folge davon, wie Modelle trainiert und bewertet werden.

Ich fasse die drei Punkte so zusammen, wie ich sie verstanden habe:

1. Schon im Vortraining ist es schwieriger, die richtige Antwort zu erzeugen, als falsche zu erkennen. Basismodelle sind deshalb von Anfang an fehleranfällig.
2. Im Feintuning werden Modelle belohnt, wenn sie eine Antwort geben. Ein ehrliches «Ich weiss es nicht» bringt keine Punkte, ein selbstbewusster Treffer schon. Also lernen sie zu raten.
3. Die gängigen Benchmarks verstärken das. Eine falsche Antwort und eine Enthaltung werden gleich schlecht bewertet, also lohnt sich Bluffen.

Der vorgeschlagene Ausweg heisst Kalibrierung: nur oberhalb einer gewissen Sicherheit antworten, sonst offen sagen, dass man es nicht weiss, und Benchmarks so umbauen, dass Enthaltungen nicht mehr bestraft werden.

![Warum Sprachmodelle bluffen](bluff "Drei Ursachen aus dem Training und der vorgeschlagene Ausweg.")

Für Vertrauen ist das zentral. Ein schlechter Bluff zerstört Glaubwürdigkeit. Ein ehrliches «Ich weiss es nicht» baut sie auf, bei Menschen wie bei Maschinen.

## Es wird schlimmer, wenn du falsch fragst

Ein zweiter Effekt fällt mir in der Praxis immer wieder auf. Wenn du weiter die falschen Fragen stellst, korrigierst du den Fehler nicht, du verstärkst ihn. Die KI bleibt gern bei ihrer Linie, mit Selbstbewusstsein, mit sauberer Struktur und mit Quellen, die seriös aussehen.

Als ich nachgefragt habe, wie die KI in der Waschanlagen-Frage auf ihre Antwort kam, wurde es noch interessanter. Sie hatte sich vor allem am letzten Teil der Frage orientiert und darin das Muster gesehen, dass jemand bequem sein will. Also hat sie zur Bewegung motiviert. Die Logik ist nachvollziehbar, die Antwort trotzdem falsch.

## In den Händen von Fachleuten ist KI enorm stark

Die Kehrseite ist die gute Nachricht. Gerade weil KI so überzeugend formuliert, ist sie in den Händen von Expertinnen und Experten unglaublich wirkungsvoll. Sie stellen bessere Fragen, erkennen schwache Antworten, hinterfragen Ergebnisse und schärfen ihre Prompts mit Kontext nach.

KI verstärkt das Fachwissen, das schon da ist. Mehr dazu im Artikel [Was KI schlägt? Erfahrung](/blog/erfahrung-schlaegt-ki/).

## Was ich konkret mache

In meinem eigenen Setup habe ich ein paar Gewohnheiten, die gegen selbstbewussten Unsinn helfen:

- In meinem Regelwerk für den Agenten steht ausdrücklich: Wenn du dir nicht sicher bist, sag es, und rate nicht. Das wirkt nicht immer, hilft aber.
- Bei Fakten, Zahlen und Zitaten verlange ich die Quelle und prüfe sie selbst. Ein Zitat in Anführungszeichen gleiche ich Wort für Wort ab.
- Ich frage nach, wie die KI zu einer Antwort kommt. Die Begründung verrät oft mehr als die Antwort selbst.
- Bei Themen, in denen ich mich nicht auskenne, nutze ich KI zum Verstehen und Fragenstellen, und hole mir die Entscheidung bei Menschen, die es wissen.

Nutze KI. Aber lagere dein Denken nicht aus. Versteh, was du liest, hinterfrag, was du bekommst, und sei besonders bei dem misstrauisch, was zu glatt klingt.

Wo ist dir zuletzt eine KI-Antwort begegnet, die überzeugend klang und trotzdem falsch war?
