---
nr: 16
slug: requirements-engineering-for-ai-agents
rubric: unternehmen
title: Requirements engineering for AI agents
description: Once AI starts acting, clean requirements engineering matters more. What I talked about at an IREB meetup and how I apply it myself.
date: 2026-06-12
release: 2026-12-25
sources: 2026-06-12 7471132329772703745, 2026-05-11 7459479319690567680
---

As soon as AI agents start planning, deciding and executing, "just build something smart" becomes a very expensive requirement.

That's why requirements engineering is exactly what you shouldn't skip in the age of agents, even if it's tempting to think the AI will figure it out.

## From AI that answers to AI that acts

In June 2026 I had the opportunity to speak at the meetup of the IREB Local Community Switzerland in Zurich about requirements engineering in the age of agentic AI. The core thesis of my talk was a shift in three stages:

- Chat models answer questions.
- Workflows execute predefined steps.
- Agents pursue goals, use tools and make decisions.

![From AI that answers to AI that acts](stufen "The more autonomy, the more the requirements matter.")

The more autonomy we give an AI system, the less success depends on the perfect prompt. It depends on clearly defining:

- clear goals
- the context in which the work happens
- boundaries and constraints
- the available tools
- success criteria the result can be measured against

In short: prompt engineering optimises the next answer. Requirements engineering defines the desired outcome.

## Why this matters especially for agents

With a chatbot you notice immediately when the answer doesn't fit, and you ask again. An agent, on the other hand, works on its own for a while. It breaks down the task, calls tools, makes intermediate decisions. An unclear requirement gets carried across many steps that way, and at the end there's a result that is technically clean and still misses the goal.

Then there's the topic of boundaries. An agent that can send emails, delete data or spend money needs explicitly stated rules about what it may do without asking and what it may not. In requirements engineering we know these as non-functional requirements and constraints. With agents they become a security question. More on that in the article on [connectors and security](/en/blog/connectors-and-security/).

## How I apply it myself

In my own projects I work with this mindset deliberately. For everything I develop with agents, my rule is: the specification comes before the code. This is called spec-driven development.

In practice that means:

1. Before the agent writes a single line of code, there's a specification: goal, external behaviour, scope.
2. I like to write requirements in the form "WHEN a condition occurs, THE SYSTEM SHALL show this behaviour". This so-called EARS notation is unambiguous and readable for people and agents alike.
3. Acceptance criteria follow the Given, When, Then pattern. That makes a result checkable instead of debatable.
4. Every specification has a section with boundaries in three tiers: what the agent should always do without asking, what it has to ask about first, and what it must never do.

![Boundaries in three tiers for an AI agent](grenzen "Always, ask first, never: the guardrail for every specification.")

This blog was built the same way. Before the first page was built, there was a specification with requirements, test criteria and exactly such boundaries, for example that nothing goes to the live domain without my approval.

That costs a bit of time at the start. Later it saves much more, because the agent far less often runs in a direction I didn't want. And if it does, it's clear whether the specification was wrong or the implementation.

## Will requirements engineering matter more, or get automated?

I asked this question on LinkedIn after the meetup too. My take: both. Agents can help enormously with eliciting and phrasing requirements, for example by analysing interviews, finding contradictions or proposing acceptance criteria. The decision about what a system should and shouldn't do stays with people, though. And the more agents implement on their own, the more weight exactly that decision carries.

What's your view: will agentic AI make requirements engineering more important, or automate parts of it away?
