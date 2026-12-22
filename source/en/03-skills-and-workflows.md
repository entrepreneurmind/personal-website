---
nr: 3
slug: skills-and-workflows
rubric: agentos
title: Skills and workflows: the moment my agent stopped being a chat partner
description: How saved workflows turn a chatbot into a co-worker, how I chain several of them together, and where I'm not yet happy with routines.
date: 2026-09-16
release: 2026-12-28
sources: 2026-09-14 7505151130688225280, 2026-09-15 7505513408029638656, 2026-09-16 7505864338058993664
---

There was a clear moment when my agent stopped being a chat partner. It was when I started writing skills.

A skill is a saved workflow. One text file that describes exactly how a recurring task gets done, step by step, including the checks at the end. Instead of explaining every single time how I want a post written, there's a file for it. The agent reads it and runs it.

In this article I describe how I use skills, how they turn into whole workflows, and where I'm honestly still standing on a construction site.

![Skills, workflows and routines in my AgentOS](stufen "Three stages: a skill does one task, a workflow chains several, a routine starts at a fixed time.")

## What a skill is for me

I have skills for drafting posts, for checking them against my voice rules, for prepping podcast shownotes, for updating my CV and for closing out a work session. Each one is a Markdown file with a trigger, a sequence of steps and a list of what gets checked at the end.

Where a skill sits decides who gets to use it. At the top are the global skills that apply anywhere: session start, session audit, weekly review and the skill that creates new skills. Everything else lives in the workstation or project it belongs to. A shownote skill has no business near my finances.

I had to add two rules after the fact, because things got messy otherwise.

The first: skills never load automatically, only when invoked. Otherwise the context fills up with instructions for work that isn't happening.

The second I learned the hard way: a skill only counts as done when its file was actually read in this session. Roughly remembering what it said doesn't count. That's exactly where checks slipped through for me, because the agent ran a checklist "from memory" and skipped items.

## How I find new skills

My simplest question for it: which task do I explain to my AI over and over? That's the first skill.

For me it was LinkedIn posts first. I kept making the same corrections, so I wrote them down. Today there's a separate file with learned patterns for that, and every draft also runs through a small check script that hard-blocks banned phrasing.

A skill doesn't have to be perfect when it's born. It gets better every time I correct something and the correction flows back into the file.

## The real test: a workflow across many tools

A single skill saves explaining. It gets really interesting when a workflow touches several tools. My best example comes from my podcast, the post-production of an episode. That used to eat an entire evening.

Today one skill steers the whole chain:

1. Pull the transcript from the recording platform.
2. Generate title options and the episode description in our established format.
3. Draft the LinkedIn post announcing the episode.
4. Run that post through my voice check.
5. Attach everything to the card on the production board and tick the checklist.

![Podcast post-production as a workflow with approvals](podcast-kette "Five steps, three of them wait for my approval (pink dot).")

The overarching skill, I call it the orchestrator, holds no logic of its own. It only calls the small skills that already existed and passes the results along.

That's the part I'd underline for anyone building something similar. Each step was already a working skill on its own, and chaining them cost almost nothing. If you start with the big workflow, you build a monster that can break in ten places at once.

At three points the chain stops and waits for me. Anything that goes public or lands in someone's inbox needs my okay. The goal was always to take out the tedious 80 percent, and that part is done.

## Tasks and routines: the honest assessment

That leaves the question whether the system also works on its own, without me opening a chat.

Tasks work well. Every workstation has its own task file. At the very top there's one inbox file where I dump whatever comes to mind, and the agent routes it into the right area. Plain text that I can read and the agent can edit.

Routines are the harder half. Two run reliably:

- A weekly review on Sunday that summarises the week across all areas and tells me where to put my focus.
- A weekly structural check that scans the whole setup for drift, fixes the mechanical things itself and flags everything that needs my judgement.

The structural check surprised me. A system made of files erodes quietly, one shortcut at a time: here a file without an entry in the index, there a rule that contradicts another one. Something scheduled has to catch that, because I won't.

What doesn't work yet: scheduled jobs are less reliable than I'd like, and they only run when my machine is awake and the app is open. I've tried a few things to get tasks done reliably while I'm on the road. More on that in the article on [session start and audit](/en/blog/session-start-and-audit/).

My honest state after several months: the reactive half of my setup is strong. The proactive half is still a construction site.

## Where you can start

If you want to start with skills yourself, pick a task you've explained at least twice this week. Write the steps into a text file, with a short list of what has to be right at the end. Next time, just hand the agent the file.

Which recurring workflow in your week has five steps and needs zero thinking? That one is a good candidate for your first workflow.
