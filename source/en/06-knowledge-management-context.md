---
nr: 6
slug: knowledge-management-context-for-ai-agents
rubric: agentos
title: Knowledge management is context for AI agents, from solopreneur to enterprise
description: Whether one-person business or large company, conversations about AI almost always end up at knowledge management. What my own setup taught me about it.
date: 2026-11-30
release: 2026-12-31
sources: 2026-11-30 7533057206070472704, 2026-09-03 7501153286914220032
---

What do large enterprises and solopreneurs have in common when it comes to AI? In my conversations with both, we surprisingly often end up at the same topic: knowledge management.

People want to organise their work and have knowledge at hand when they need it. When that knowledge is spread across different tools, documents and heads, finding the right context takes time. And an AI agent needs exactly that context too.

## Context beats prompt

Early in 2026 I predicted that context engineering would overtake prompt engineering. My experience since then has rather confirmed it.

A good prompt improves the form of an answer. The right context decides whether the answer fits your situation at all. A model that knows your clients, your decisions and your project status writes a better proposal with an average prompt than a model with a perfect prompt and no background.

For me that means: I'd rather invest my time in well-sorted context than in the next prompt template.

## What that looks like for me

My AgentOS gives my AI tools access to the context I've organised around my work:

- workstations and projects for different areas
- a memory for decisions and project status
- skills and integrations for recurring tasks

Abstract structure convinces nobody. So here are two of my workstations, the way they actually look.

![Two workstations with the same skeleton](zwei-workstations "Content and development are completely different in substance and still built the same way.")

The content workstation has its own rules for how posts get written and its own memory of what performed and what didn't. There's a subfolder per channel. Inside the LinkedIn one are ideas, drafts, published posts and a file of voice learnings that grows every time I correct a draft. The agent reads that file before it writes a single line.

The development workstation holds my website, small tools and side projects. It has its own hard rule: specification before code. Every sub-project gets the same skeleton, so I can jump between them without re-explaining anything.

Different domains, same shape. That's the actual payoff. For every new area of my life, I copy a skeleton and fill it. And when I open a new area next month, the agent already knows how to work in it.

All in all, I spend less time explaining the same background and can pick up where I left off. Working with AI has become clearly more efficient for me. At the end of November I also presented these experiences in the swissAI weekly call.

## What stays the same in a company

A folder of text files is no solution for a company with 500 people. A few principles still carry over surprisingly directly:

- Every fact has one source. If the same information sits in three places, it's soon wrong in two of them, and an agent reliably picks the wrong one.
- Knowledge needs a trigger. An agent should read the expense policy when it answers an expense question, and not the entire intranet for every request.
- Structure follows the work. Levels by area, team and project are readable for people and agents alike.
- Rules and facts belong apart. A policy changes rarely, a project status daily.

## What's different in a company

Three things make it noticeably harder in larger organisations.

First, permissions. In my setup the agent sees everything, because everything is mine. In a company an agent may only see what the person it works for is allowed to see. If you don't think that through from the start, you build a very convenient data leak.

Second, the many authors. My memory is maintained by one person. In a company, dozens of people write into the same systems, each with their own habits. Without clear ownership per knowledge area, the context goes stale faster than an agent can use it.

Third, the tools. Knowledge lives in SharePoint, Confluence, Notion, Teams chats and mailboxes, often all at once. Integration is a project of its own before an agent answers a single question.

For me that argues for starting small: one area, one clear owner, a manageable knowledge base, and then checking whether the agent's answers get better.

## Where you can start

Alone or in a team, the opening question is the same: which area of your work costs you the most explaining time today? That's where the first workstation pays off.

For me it was content, because that's where I made the same corrections every week. For an accountant it might be the client overview, for a sales team the knowledge about open proposals.

I'm curious how you do it: how do you organise your knowledge so your AI tools find the right context?
