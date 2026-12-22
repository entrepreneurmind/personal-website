---
nr: 17
slug: bot-workflow-or-agent
rubric: unternehmen
title: Bot, workflow or agent: a cheat sheet to tell them apart
description: Language model, AI workflow, AI agent: the terms get mixed up all the time. Three levels that show you what really is an agent, with examples from my day to day.
date: 2025-08-13
release: 2026-12-23
sources: 2025-08-13 7361279100897894401
---

Language models, workflows, agents: isn't it all the same thing? In many conversations and product descriptions it sounds that way. Since the big vendors started adding agent modes to their chat apps, the lines have blurred even further.

For decisions in a company it's still worth distinguishing cleanly. An agent needs different data, different guardrails and a different budget than a chatbot. Here's my cheat sheet with three levels.

![Three levels of AI systems](stufen "The question of who decides the path separates the three levels.")

## Level 1: language models

Language models in a chat are chatty, passive geniuses. They answer you as soon as you ask something, but can't move a finger on their own. A typical example is the AI assistant in a messenger that you address directly in the chat.

That's enormously useful for phrasing, summarising, translating and brainstorming. But every step starts with you, and the result is text on a screen.

## Level 2: AI workflows

With a workflow you draw the map, and the model follows it. A classic example is retrieval augmented generation, RAG for short: fetch documents, answer with them, done. Or a flow where an incoming invoice gets read, checked and transferred into accounting.

Helpful, and still you make every decision about the path yourself. The model handles individual steps, the order is fixed.

An example from my own day to day is the post-production of my podcast. Pull the transcript, suggest titles, draft the post, check it, file it: the order is fixed, the model fills in the individual steps. That's a classic workflow, even if it feels pretty magical in practice. More on that in the article on [skills and workflows](/en/blog/skills-and-workflows/).

## Level 3: AI agents

With an agent you make the model the decision-maker. An agent can:

- reason and plan a path to the goal
- act, meaning call tools, click buttons, run code
- iterate, meaning judge its own result, improve it and repeat

Autonomy is the difference. The agent sets the course, and the human sets goal and boundaries.

When I give my AgentOS a task like "build the page according to this specification and check that all links work", the agent decides for itself which files to read, in what order to proceed and when it's done. That's level three.

## The rule of thumb

If it can't decide, it isn't an agent.

This simple question helps me in conversations with clients and vendors. Many products sold as "agents" turn out, on closer inspection, to be well-made workflows. That's fine, workflows are often more reliable, cheaper and easier to check. You just should know what you're buying.

## Which level fits what?

My rough orientation:

1. A language model in a chat, when a person accompanies every step anyway and the result is text.
2. A workflow, when the process is always the same and mistakes are expensive. Here predictability matters more than flexibility.
3. An agent, when the path to the goal looks different every time and the effort for context, guardrails and control pays off.

Companies are noticeably moving towards agents, for good reasons. The efficiency gains and the quality of the results can be impressive. But if you start directly at level three without the foundations of context and requirements, you'll be disappointed quickly. More on that in the article on [requirements engineering for AI agents](/en/blog/requirements-engineering-for-ai-agents/).

At which level do you work most today, and which task would you give a real agent first?
