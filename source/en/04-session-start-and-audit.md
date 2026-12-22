---
nr: 4
slug: session-start-and-audit
rubric: agentos
title: Session start and audit: two habits that do more than clever prompts
description: Why my agent starts and ends every session the same way, how corrections become rules, and what I learned about delegating from my phone.
date: 2026-09-30
release: 2026-12-29
sources: 2026-09-22 7508053938223501312, 2026-09-30 7510943285394161665
---

Two small habits fixed more in my agent setup than any clever prompt. One sits at the start of every session, the other at the end.

Sounds like very little. It's the part that makes the system get better over time, so it doesn't start every day with the same misunderstandings.

## Session start: read first, then work

Before my agent touches a task, it reads two files: the rulebook and the memory file. Nothing else. Then it confirms it's ready and waits for the actual task.

If I skip this step, the agent jumps into the work with half the context it should have. It then writes with the German sharp S although I want Swiss spelling, for example, or suggests three variants although the rulebook says I want one clear recommendation. None of that is dramatic, but it costs a correction round every time.

By now the session start does a bit more. It checks which connections to other tools are currently available, and on every tenth start it tests whether the logins are still valid. That way I notice an expired connection at the beginning and not in the middle of a task.

## Session audit: what changed today?

At the end of a session, a second pass runs over the whole conversation. The agent looks for four things:

1. What did I correct?
2. Which preference did I state out loud?
3. Which decision got made?
4. Which task came up that nobody wrote down?

Everything it finds goes into the right file. Rules into the rulebook, facts into memory, open items into the task list.

![How a session runs with start and audit](kreislauf "What I correct today sits in the rulebook as a rule tomorrow.")

This is the part that makes the setup stronger over time. A correction I make today becomes a rule tomorrow. Without the audit, every session starts with the same misunderstandings.

An example from my day to day: I told the agent several times that I don't want to see a single dash used as a pause in any text. Since that correction sits in the rulebook and a check script catches it as well, I don't have to say it anymore. The same goes for many smaller preferences I would never have written down consciously.

The downside is manageable: it takes a few extra seconds to start and close each session. And sometimes the audit suggests something I don't want to keep at all. Then I say no, and it stays out.

## Why this doesn't happen automatically

Most of the big vendors have built some kind of memory into their apps by now. Supposedly the model remembers what matters. My problem with that: I never know what it remembered, and I can't decide whether something is a rule or a fact.

The audit makes this step visible. At the end of every session I see in black and white what's about to change, and I can approve or delete it. Only that way do I trust what my agent knows about me.

## Delegating from my phone

The next step felt obvious. I wanted to send a task from my phone, say on the train, and find it done when I get home. I tried two routes.

The first: send tasks into a hosted cloud environment. Clean, but my context is missing there, and my context is the entire point.

The second: run the agent on my own machine, with access to my folder. That route won, because there the agent works with the real files. What comes back is finished work I can open.

My first idea was to use an old gaming PC as an always-on machine. Plenty of power, can run around the clock. After about three weeks of testing the result was sobering. On Windows, scheduled jobs kept getting stuck or never finished. On the Mac the same skills and workflows ran much more stably, and working through the Claude and ChatGPT desktop apps was far more pleasant than through the terminal alone.

So today my setup runs on the Mac. The open construction site is the same as with routines: a laptop goes to sleep when I close it. A machine that runs permanently is the next building block I'm looking at.

## What I'd pass on to you

You don't need a big system for these two habits. One file with your rules is enough to start. Ask your agent to read it at the beginning and, at the end, to write down what you corrected today. After two weeks you'll notice how much less you have to repeat.

How much of what you teach your AI survives past the current chat?
