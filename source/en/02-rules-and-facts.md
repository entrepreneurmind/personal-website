---
nr: 2
slug: rules-and-facts-how-my-agent-sorts-context
rubric: agentos
title: Rules and facts: how my agent sorts context
description: Two types of files, three levels and one folder for reference material. This is how I keep the context for my AI agents sharp and cheap.
date: 2026-09-09
release: 2026-12-27
sources: 2026-08-26 7498264475754500096, 2026-08-21 7496442234288967681, 2026-09-09 7503342714508230657
---

My entire agent setup runs on two types of files. One holds rules, the other holds facts. That sounds trivial, and it still took me a while to take it seriously.

This article is about how I sort context for my AI agents: which file holds what, why there are levels, and what a separate folder for reference material is good for. If you don't know yet what my AgentOS is, start with [the introduction](/en/blog/agentos-folder-of-text-files/).

## Rulebook and memory

The rulebook describes how I want things done. For example: write in Swiss spelling. Give me one clear recommendation, not three options. Ask before you spend money. This file changes rarely.

The memory file describes what is true right now. Who has which role, what got decided and why, what state a project is in. This file changes constantly.

![Rulebook and memory compared](regeln-fakten "Two file types with a different job and a different pace.")

To sort anything new, I ask two questions:

1. Does it prescribe behaviour? Words like "always", "never" or "before you do X, do Y" are the signal. Then it goes into the rulebook.
2. Does it describe something that could be different next month? Then it goes into memory.

Why does the separation matter so much to me? If you mix the two, over time you get a swamp of custom instructions nobody maintains anymore. I went through that myself, and I see it often when someone shows me their prompts. Rules should stay short and stable. Facts should grow and get corrected. Kept apart, both stay useful.

By now each of these files also has a ceiling in my setup. A rulebook may be at most 200 lines long. If it grows beyond that, the detail moves into its own file and the rulebook only points to it.

## Levels: why the setup scales at all

The second decision that let my setup grow was levels. There are three.

Level 0 is the ground floor. It holds the rules that always apply, the memory that spans everything, and the skills I use anywhere.

Level 1 are the workstations, one per area of my life: content, development, consulting, finances, health and so on. Each one has its own rules, its own memory and its own task list.

Level 2 are projects. When a topic inside a workstation grows its own contacts, deadlines and scope, it gets its own folder, built like a workstation.

![The three levels of my AgentOS](ebenen "The same skeleton at every level: rules, memory, tasks, resources, skills.")

Every level carries the same skeleton: rules, memory, tasks, resources, skills. That buys me two things.

First, the agent never loads everything. It loads the level the task belongs to. When I write a LinkedIn post, it doesn't need to know anything about my tax return. That keeps the context sharp and the cost low, because less text goes through the model per request.

Second, a new area of my life is just a copied skeleton. After about fifteen minutes it's running.

## One rule I had to enforce with myself

A fact lives at exactly one level. Everywhere else there's only a pointer to it.

I learned that the hard way. As soon as I noted a detail a second time two levels up, the two copies started drifting apart. When something changed, I updated only one copy, and the agent picked the old version one time and the new one the next.

My rule of thumb today: a fact belongs at the lowest level where it is fully true. What concerns only one project lives in the project. What applies to all projects of a workstation lives in the workstation. What cuts across everything lives at the top.

## The folder I underestimated the most

Every level also has a folder for resources. It holds reference material the agent reads only when a specific trigger hits.

In mine you'll find, for example:

- my voice principles, so anything written in my name actually sounds like me
- design systems, so a deck comes out in the right brand without me saying so every time
- source material like transcripts, exports and analyses
- method documents for work I want done a particular way

The more important half is the trigger. Next to every resource there's one line saying when to read it: "Before any text in my name." "Before building a deck." By default, nothing loads.

A second rule came much later: inputs and outputs live in separate folders. Source material on one side, generated files on the other. Whatever gets replaced by a newer version moves into an archive instead of being overwritten.

That looks like housekeeping. It's also exactly what stops the agent from confidently quoting a file I replaced three weeks ago.

## What I take away from it

If I boil it down to one thought: context is only valuable when it's sorted. One huge prompt with everything in it feels thorough, but it makes the agent slower, more expensive and less reliable.

You don't need a complete system for this. Start with two files, one for rules and one for facts, and ask yourself with every new entry which one it belongs in. The levels come by themselves once a file gets too long.

I'm curious how you handle it today: do you keep your AI's rules apart from its facts, or is it all one long prompt?
