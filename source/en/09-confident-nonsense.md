---
nr: 9
slug: confident-nonsense
rubric: alltag
title: Confident nonsense is the real risk of AI
description: AI produces answers that sound right. If you don't know the topic, you can't judge them. Why models bluff and how I deal with it.
date: 2026-02-19
release: 2026-12-24
sources: 2026-02-19 7430140376021151744, 2025-09-18 7374317504636276736
---

Generative AI doesn't simply produce answers. It produces answers that sound right. That's no news, and still many people underestimate it in their daily work.

If you don't know a topic, you can't judge the answer. Then you take nonsense home as knowledge. To me that's the real risk of AI, much more than the science-fiction scenarios people like to talk about.

## The car wash

In early 2026 a ChatGPT conversation went viral. Someone asked, roughly, whether they should walk or drive to the nearby car wash. The AI recommended walking. That you need the car at the car wash didn't occur to it.

For us that's obvious, which is exactly why it was funny. It gets interesting when the gap is no longer obvious.

A developer looking at AI-generated code instantly spots an API key exposed in the frontend. Obvious to them. Invisible to someone without programming experience, and the code runs, after all.

AI works like that everywhere. If you lack domain knowledge, you lack the filter. And without a filter, you confuse fluency with truth.

## Why models bluff

In September 2025 OpenAI published a paper explaining why language models hallucinate. The core message surprised me back then: the problem is to a large extent a consequence of how models are trained and evaluated.

I'll summarise the three points the way I understood them:

1. Already in pre-training, generating the right answer is harder than spotting wrong ones. Base models are therefore error-prone from the start.
2. In fine-tuning, models get rewarded for giving an answer. An honest "I don't know" earns no points, a confident hit does. So they learn to guess.
3. Common benchmarks reinforce this. A wrong answer and an abstention get scored equally badly, so bluffing pays off.

The proposed way out is called calibration: only answer above a certain confidence, otherwise say openly that you don't know, and rebuild benchmarks so abstentions are no longer punished.

![Why language models bluff](bluff "Three causes from training and the proposed way out.")

For trust this is central. A bad bluff destroys credibility. An honest "I don't know" builds it, in people as in machines.

## It gets worse when you ask the wrong way

A second effect keeps catching my eye in practice. If you keep asking the wrong questions, you don't fix the mistake, you reinforce it. The AI happily sticks to its line, with confidence, with clean structure and with sources that look legit.

When I asked how the AI arrived at its answer in the car wash case, it got even more interesting. It had mainly gone by the last part of the question and seen the pattern of someone wanting to be lazy. So it motivated them to get some exercise. The logic is understandable, the answer is still wrong.

## In the hands of experts, AI is extremely strong

The flip side is the good news. Precisely because AI phrases things so convincingly, it's incredibly effective in the hands of experts. They ask better questions, spot weak answers, challenge outputs and sharpen their prompts with context.

AI amplifies the expertise that's already there. More on that in the article [What beats AI? Experience](/en/blog/experience-beats-ai/).

## What I do in practice

In my own setup I have a few habits that help against confident nonsense:

- My rulebook for the agent states explicitly: if you're not sure about something, say so, and don't guess. That doesn't always work, but it helps.
- For facts, numbers and quotes I ask for the source and check it myself. A quote in quotation marks gets compared word for word.
- I ask how the AI arrived at an answer. The reasoning often reveals more than the answer itself.
- On topics I don't know well, I use AI for understanding and for asking questions, and get the decision from people who know.

Use AI. But don't outsource your thinking. Understand what you read, question what you're given, and be especially suspicious of what sounds too smooth.

Where did you last come across an AI answer that sounded convincing and was still wrong?
