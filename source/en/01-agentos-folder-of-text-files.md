---
nr: 1
slug: agentos-folder-of-text-files
rubric: agentos
title: My AgentOS is a folder of text files
description: Why my entire setup for AI agents consists of Markdown files and folders, what that gives me and what it costs me.
date: 2026-10-13
release: 2026-12-29
sources: 2026-08-05 7490653235532218369, 2026-08-18 7495355088308305920, 2026-08-17 7495037218734936064, 2026-10-13 7515726954814160896
---

When I show someone my agent setup, most people expect something more impressive. An app, a dashboard, some kind of platform. What they actually see is a folder. Inside are more folders and text files in Markdown, synced like everything else on my machine.

That's my AgentOS. I've used it every day since mid 2026, through several bigger rebuilds, and by now it carries a good part of my work: writing, research, presentations, producing my podcast, small software projects. In this article I explain why I deliberately chose something this unspectacular.

## The problem I wanted to solve

If you work with ChatGPT, Claude or Copilot regularly, you know the pattern. The agent forgets what you told it last week. Every new chat starts from zero. You explain your projects, your clients and your preferences again and again.

So you end up doing the context work yourself, every single time. That's exactly where most people I meet in workshops and conversations get stuck.

My goal was a setup I can hand work to the way I would to a personal assistant. An assistant is only as good as what it knows about you, your projects and your rules. So I took care of the context first and only then of the tools.

I borrowed the basic idea from Jeff Su, who works with a similar folder structure. I adapted it to my own requirements and have extended it quite a bit since.

![Structure of my AgentOS with folders, text files and the model](aufbau "Three layers: folders give the structure, text files hold the context, the model reads only what the task needs.")

## What's in the folder

At the very top sit two files that always apply: a rulebook (how I want things done) and a memory file (what is true right now). Below that, every area of my life has its own folder. I call them workstations: content, consulting, development, finances, health and a few more. Each workstation again has its own rules, its own memory and its own task list.

On top of that there are skills, saved workflows for tasks that repeat, and resources like my writing rules or my design system. How these levels work together is explained in more detail in the article on [rules and facts](/en/blog/rules-and-facts-how-my-agent-sorts-context/), and the skills in the article on [skills and workflows](/en/blog/skills-and-workflows/).

The model itself, whether Claude, GPT or another one, reads exactly the part of the folder that belongs to the task at hand. The intelligence sits in the model, the context sits in my files.

## Why plain text files

The plainness is the reason it works. Four points convinced me:

- Text is readable by every model, today and in two years.
- I can open any file and see exactly what my agent knows about me.
- When something is off, I fix it in a text editor. No support ticket, no waiting for a feature.
- The folder syncs and backs up like any other. It's mine.

Most built-in memory features from the big vendors are a black box. You never quite see what got stored, or why the thing suddenly answers differently than last week. In my folder I can read it, line by line, and delete what I don't want.

## A deliberate bet on open formats

The entire context sits in open files on my own drive. That was a deliberate decision, and it has two sides.

![Benefits and effort of an AgentOS in open text files](bilanz "What the open format gives me and what it costs me.")

What it gives me: I switch models whenever a better one shows up, and the context stays. Today I read the same files with Claude and with OpenAI's Codex, and a small pointer file is all it takes. I can see everything my agent knows. And I move when I decide to, on my own schedule.

What it costs me: I built it and I maintain it. Nobody ships me an update. Some things a native feature does in one click take me a file and a rule. And there's a real learning curve, this is not a download.

Would I decide differently today? No, despite those drawbacks. Models and platforms will keep changing faster than any of us can move our way of working. The context I've built is the part I want to survive all of that.

## What others made of it

I've shown the setup to quite a few people over the past months, and the reaction surprised me every time. Almost always the same sentence: this finally solves the context problem.

My favourite story comes from Michael Mey from the swissAI community. On a panel he had said he would never let an AI build his slides. Shortly after, with his own AgentOS built on my package, he had his slides generated one hour before his slot at an AI barcamp and presented them as PowerPoint karaoke. Afterwards he wrote (in German) that my package holds up.

For me that's the real test. A setup made of folders and text can be handed over, copied and adapted without anyone installing software.

## Where it still falls short

To avoid a wrong impression: the system isn't finished. Maintenance takes time, especially when rules are spread across several levels and quietly contradict each other. Recurring jobs that should run without me are still the least reliable part (more on that in the article on skills and workflows). And every new feature from the big vendors raises the question whether I'm building something myself that will soon come built in.

Still, it's the best thing I've used so far. When a new model comes out tomorrow, I open it in the same folder and keep working.

If you want to build your own setup in this direction and don't know where to start, feel free to reach out. And if you already have one, I'm curious: where does your setup lose context first?
