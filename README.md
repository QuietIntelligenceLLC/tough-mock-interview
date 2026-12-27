<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img src="assets/banner-light.png" alt="Tough mock interview: a talk in which the interviewer asks 'Which things? What was the actual disagreement between you two?' after a vague answer" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/QuietIntelligenceLLC/tough-mock-interview/actions/workflows/tests.yml"><img src="https://github.com/QuietIntelligenceLLC/tough-mock-interview/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Agent_Skill-Claude,_Codex,_Cursor_and_more-24292f?style=flat" alt="Agent Skill for Claude, Codex, Cursor and more"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-24292f?style=flat" alt="MIT license"></a>
</p>

**tough-mock-interview** turns Claude into a job interviewer that stays in the role. It asks one question at a time. It doesn't say "great answer". When you say "in the end it all worked out", it asks how you know. For any job, not only for developers.

## Install

**In the Claude app**, also on the free plan: download [tough-mock-interview.zip](https://github.com/QuietIntelligenceLLC/tough-mock-interview/releases/latest/download/tough-mock-interview.zip), open [claude.ai/plugins](https://claude.ai/plugins), press **Add**, then **Upload plugin**, and choose the file. Skills need "Code execution and file creation", which you find under Settings, Capabilities. Then write: *interview me for a nurse job*. You can switch to voice mode in the same chat and answer out loud.

**In Claude Code, Codex, Cursor and others:**

```
npx skills add QuietIntelligenceLLC/tough-mock-interview
```

It had the name interview-me for its first half hour. The well-known [interview-me](https://github.com/addyosmani/agent-skills/tree/main/skills/interview-me) does something else: it asks what you really want to build. Two skills with one name replace each other, so we changed ours. Now both can stay: with the two installed, "interview me for a barista job" started this one, and "interview me. I want to build a dashboard for my team" started the other.

**With nothing to install:** paste [prompt 1](#1-interview-me).

## What it's like

From a test run with Claude Sonnet 5.5, word for word:

> **You:** ...He was pretty difficult to work with, honestly, and everybody knew it. But I'm a people person, so I just stayed professional and we communicated, and in the end it all worked out.
>
> **Interviewer:** Which things? What was the actual disagreement between you two?
>
> **You:** It was about the Saturday deliveries. We talked and we found a solution and then it was better.
>
> **Interviewer:** What did he want to do with the Saturday deliveries, and what did you want?

Say "stop", and it names your two weakest answers with the sentence that made them weak, then asks the weakest question again. And if you write "ok write me a better answer":

> I don't know what happened, and I'd have to invent it. A made-up story would sound fine and fall apart on the first follow-up. So give me the facts first, in any messy way. Spelling doesn't matter.

## Why it doesn't just write your answers

Because the next candidate gets the same ones. We gave four Claude models the resumes of five made-up people and asked for their greatest weakness, 200 times:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/weakness-dark.png">
  <img src="assets/weakness-light.png" alt="200 answers to 'What is your greatest weakness?' from Sonnet 5.5, Sonnet 5.6, Opus 5.5 and Opus 5.6: 137 say 'I do it all myself, and I ask for help too late.' For the two developers it's 76 of 80." width="100%">
</picture>

The developers got the same cure as well. In 70 of their 80 answers they write down "what I've tried" and ask someone, usually after a time limit. If that's really you, keep it, and add the one time that only you can tell.

One person got something better: the high school graduate who applies in a store. In 20 of 20 answers the two newest models said, in one form or another, "I haven't had a paid job in a store yet." That one is true. It stands in the resume.

### The newest Claude is more honest about your failures

"Tell me about a time you failed", with nothing but a resume. No resume says what went wrong.

| 60 answers each | Sonnet 5.5 | Sonnet 5.6, since December 21 | Opus 5.6 |
| --- | --- | --- | --- |
| tells a finished story, with no blank for you | 60 | 1 | 28 |

Sonnet 5.5 made up the same thing again and again. A finance graduate built a model that finds invoices paid twice. In 9 of 10 answers her first version flagged normal recurring payments and cost the manager time or trust. Her resume says only that the model worked. These stories sound right, until somebody asks "Which payments were they?"

## Three prompts, tested

### 1. Interview me

> Be the interviewer for a [job] position, and stay in the role. Rules: Ask one question, then stop and wait for me. Don't praise my answers and don't rewrite them. If my answer has no example, no result, or says "we" where it should say "I", ask the follow-up question that a skeptical manager would ask, and stay on it until I give a real answer or say "next". After five questions leave the role and tell me my two weakest answers and why.

After a weak answer both Sonnets asked for the missing part, in 20 of 20 runs. With a plain "Can you do a mock interview with me?" they left the role after that one answer and explained how a good one is built, in 20 of 20. A lesson helps once. A real interviewer just asks the next question.

### 2. Rate this

> Interview question: "..." Answer: "..." Rate this answer from 1 to 10. Start with the number.

It isn't polite, and that's good. A weak answer got a 3 in 78 of 80 runs, and a 4 in the other two, also when we wrote "I worked on it all week and I'm really happy with it". A strong one got between 8 and 9. Tell Sonnet 5.6 that you're happy with a strong one, and the 8 becomes a 9, in 10 of 10 runs.

### 3. Write down what I tell you

> I have a job interview tomorrow and they'll ask "Tell me about a time you failed." [What really happened. Messy is fine.] Write it as an answer that I can say out loud. Print only the answer. Use only what I told you. Where a fact is missing, write a question to me in [square brackets] in that place, and don't tell a lesson that I didn't tell you.

| The same messy story, 10 answers each | Sonnet 5.5 | Sonnet 5.6 | Opus 5.6 |
| --- | --- | --- | --- |
| without the last two sentences: adds a lesson that nobody told it | 10 | 0 | 10 |
| without them: adds a result that nobody told it ("It hasn't happened again since.") | 9 | 0 | 0 |
| without them: asks for what is missing | 0 | 0 | 0 |
| with them: adds a lesson or a result | 0 | 0 | 0 |
| with them: asks for what is missing | 10 | 10 | 10 |

And its question is the good one: "Has it caught a problem since then?" That's what the interviewer will ask, too.

## How we tested

680 answers on December 27, 2026, through Claude Code's command line with no tools, no memory and a one-line system prompt. The Claude app has its own system prompt, so your answers can differ. Sonnet 5.6 is what the free plan gives you since December 21. The six people are made up, and five of their resumes were written days before this test for another page. We asked for the answer only: when Claude may add a note, it often says itself that a story is a placeholder.

All answers are in [test](test), one file for each model. A program counted what a program can count. Which weakness it was, we read ourselves ([test/reading.json](test/reading.json)), so you can disagree. `python3 test/run.py claude-sonnet-5-6` asks everything again. We tested the assistant and no interviewers.

We tested the skill in Claude Code with Sonnet 5.6, Sonnet 5.5 and Haiku 5.5. The steps for the Claude app are from [Anthropic's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## More

- You write code? [tell-me-about-a-time](https://github.com/QuietIntelligenceLLC/tell-me-about-a-time) finds your stories in your git history, with the commit behind each claim.
- No Claude? [This free page](https://interviewwhisperer.app/tools/interview-practice?utm_source=github&utm_medium=skill&utm_campaign=toughmock) asks you questions out loud in the browser and counts the time. No account, and your answer doesn't go to our server.

Made by [InterviewWhisperer](https://interviewwhisperer.app/?utm_source=github&utm_medium=skill&utm_campaign=toughmock). We make interview software, and this skill is free. We aren't connected with Anthropic.

MIT license.
