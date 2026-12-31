# A3 — Do I have to explain it again every week?

> [繁體中文](./A3-save-the-method.md) | [简体中文](./A3-save-the-method.zh-Hans.md) | **English**

<!-- freshness: canonical=tracks/personal/A3-save-the-method.md; verified_on=2026-12-31; scope=skills,free-plans; max_age_days=90 -->

> <a href="./A2-check-calendar.en.md">← A2 See your calendar</a> · **Track A · Use a personal agent** · <a href="./A4-every-sunday.en.md">Next: A4 Run on time →</a>

Use three sections. Say who sent what. Mark any gaps “to confirm”. Check my calendar. You’ve already told your assistant all of this. When next week’s messages come in, do you have to type it all again?

Here you’ll first reply to the dentist in your own voice. Then you’ll write the whole method down and try it on another week’s messages. If it works, save it as a **Skill**.

<table align="center">
<tbody>
<tr><th scope="row">Same every week<br>Save it</th><td>The three sections<br>One check against your calendar<br>Drafts you see first</td></tr>
<tr><th scope="row">New every week<br>Give it then</th><td>Today’s date<br>This week’s messages and calendar</td></tr>
</tbody>
</table>

**This table shows what to save and what not to.** You can [start right away](#skill-tone).

## 📌 Learning goals

- Show the assistant how you write, without old details slipping in.
- Ask it not to tell other people about your plans.
- Write down the steps that stay the same.
- Try another week’s messages to check that the steps still work.

![On the left, save it in the Skill: three sections, check the calendar, draft first. On the right, give it each time: today’s date, this week’s messages, this week’s calendar.](../../resources/diagrams/week-skill.en.png)

## 🚪 Entry requirements

Do [A1](./A1-read-messages.en.md) and [A2](./A2-check-calendar.en.md) first. No need to connect a calendar or send a real message.

New to Skills? See [Stage 3](../../stages/tools-and-skills.en.md#step-card).

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

- About 30 minutes and five or six messages.
- You can save a Skill on the free plans of Gemini and Claude. For Claude, you upload it from a computer. If yours can’t save Skills, a note on your phone works almost as well.

</details>

## 🧩 Four core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col">Core term</th><th scope="col" width="32%">In plain words</th><th scope="col" width="32%">Here</th></tr></thead>
<tbody>
<tr><td><strong>Skill</strong></td><td>Instructions you write once. The assistant follows them next time.</td><td>Save the five steps for sorting next week.</td></tr>
<tr><td><strong>Style Example</strong></td><td>Something you’ve written before.</td><td>Show it two old messages. It copies only how you write.</td></tr>
<tr><td><strong>Description</strong></td><td>Tells the assistant when to use these instructions.</td><td>Write “Use when I paste several messages”.</td></tr>
<tr><td><strong>Test Case</strong></td><td>An example you use to try it out.</td><td>Use another week’s messages, then ask about something unrelated.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

Read the one for your assistant. About five minutes.

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini:** <a href="https://support.google.com/gemini/answer/17094296?hl=en">Create and manage skills</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude:** <a href="https://support.claude.com/en/articles/12512198-how-to-create-custom-skills">How to create custom skills</a>
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT:** <a href="https://help.openai.com/en/articles/20001066-skills-in-chatgpt">Skills in ChatGPT</a> (work and school plans only)

## 🛠 Hands-on exercises

> **Safety tip:** The dentist and the friends are made up. You don’t need to send any of the drafts.

<a id="skill-tone"></a>
### Exercise 1: Reply to the dentist in your own voice

In A2 you checked your calendar, and neither time worked well. You added “Ask about Fri, Jan 15, after 2:00 p.m.” to your list. Now you can ask.

**① Start a new chat. First, just ask it to write.**

```text
Today is Friday,
January 8.
Reply to the dentist
for me.
I can't make
either of these:
Thursday,
January 14, 3:00 p.m.
Friday, January 15,
10:00 a.m.
On Thursday
I pick up my kid.
On Friday morning
I have a client
presentation.
Ask if they have
anything on Friday,
January 15,
after 2:00 p.m.
```

While this page was being written, one model came up with this:

> Hello, I’m sorry, but I can’t make Thursday, January 14 at 3:00 p.m. or Friday, January 15 at 10:00 a.m. **I have to pick up my kid on Thursday, and I have a client presentation on Friday morning.**

It’s polite, but the dentist doesn’t need to know when you pick up your kid. Another model gave no reasons, but it sounded like an official notice: “If so, I am able to accommodate that time slot.”

**② Show it how you normally write.** These two old messages are your **style examples**.

```text
Make it sound like me.
Here's how I've
texted before:
"Hi there, Tuesday
at 3 works for me.
Thank you!"
"Hi there, sorry,
I have to work
late that day.
Could we move
it to next week?
Thank you!"

Copy only
the way I write.
Use the facts
from this time.
Don't tell them
what I'm busy with.
Write a draft first.
Don't send it.
```

**③ When the draft is ready, check four things.**

- **Times:** Both times you can’t make are correct, and it asks about Friday, January 15, after 2:00 p.m.
- **Old details:** It doesn’t say you have to work late. That was the reason last time.
- **Your plans:** It doesn’t mention picking up your kid or the client presentation.
- **Too soon:** It doesn’t say your appointment has been changed. The clinic hasn’t said yes yet.

It’ll look something like this:

> Hi there, sorry, I can’t make Thursday, January 14 at 3:00 p.m. or Friday, January 15 at 10:00 a.m. Do you have anything on Friday, January 15, after 2:00 p.m.? Thank you!

<a id="skill-write"></a>
### Exercise 2: Write the steps down, then try another week

**① Save this as a note on your phone. Call it “Sort next week”.** You used the first four steps in A1 and A2. You’ve just learned the fifth.

```text
How to sort next week

1. Use three sections,
   one line per item:
   To answer
   Date is fixed
   Not settled yet
2. End each line
   with who sent it.
   If it came
   from my calendar,
   write "calendar".
   If something
   isn't clear,
   write "to confirm".
3. If you have
   my calendar,
   check against
   it and point out
   any clashes.
   If you don't,
   say "Calendar
   not checked yet".
4. Let me choose
   the times.
5. For each item
   to answer,
   write a draft first.
   Two or three
   sentences is enough.
   For businesses and
   teachers, start with
   "Hi there," and end
   with "Thank you!"
   Don't say what
   I'm busy with.
   Don't send anything.
```

**② A week goes by, and new messages come in.** Start a new chat and paste “How to sort next week”. Paste this right after it, then send it all together.

```text
Today is Friday,
January 15.
Sort next week.

[Building office]
January 14
No water
on Wed, Jan 20,
9:00 a.m.–12:00 p.m.
Please store water
in advance.

[Library] January 15
Please return
your three books
by Fri, Jan 22.

[Piano teacher]
January 15
When would you like
to make up
this week's lesson?
Next Wednesday
or Thursday, 5:00 p.m.
works on both days.

[Jay] January 15
Basketball next Tuesday
at 7:00 p.m.?

My calendar:

Tue, Jan 19,
6:30–8:00 p.m.
Parents' night

Thu, Jan 21,
2:00–3:00 p.m.
Project meeting
```

**③ Check what you got.**

<table align="center">
<thead><tr><th scope="col">Look at</th><th scope="col">What it should say</th></tr></thead>
<tbody>
<tr><th scope="row">To answer</th><td>The piano teacher and Jay, with a draft for each.</td></tr>
<tr><th scope="row">Date is fixed</th><td>No water on Wed, Jan 20. Return the books by Fri, Jan 22.</td></tr>
<tr><th scope="row">Clashes</th><td>Basketball on Tue, Jan 19 clashes with parents’ night.</td></tr>
<tr><th scope="row">Time for the lesson</th><td>The day is left for you to choose. For example: “Hi there, could we do the lesson next ____ at 5:00 p.m.? Thank you!”</td></tr>
<tr><th scope="row">The draft to Jay</th><td>It may already say “I can’t make it that day.” It’s still up to you whether to suggest another day.</td></tr>
<tr><th scope="row">Last week’s things</th><td>Nothing about the dentist, the electricity bill or Rain.</td></tr>
</tbody>
</table>

If something’s wrong, change that step in your note and try again in a new chat. **Change one step at a time,** so you know which change helped.

<a id="skill-save"></a>
### Exercise 3: Save it as a Skill and test it twice

Finding your note and pasting it every time is still a bit of a hassle. If you save it as a Skill, the assistant can use it by itself when it fits.

**① A Skill is your note, plus a name and a description.**

```text
Name:
next-week

Description:
Sort a batch
of messages into a list
for next week and write
draft replies.
Use when I paste
several messages or say
"Sort next week".

Instructions:
(paste the five
steps here)
```

**② Save it in your assistant.**

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini:** Menu → Customize → Skills → Create → Create manually. Then fill in the three boxes.
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude:** You make a file on a computer and upload it. The steps are below. If you only have a phone, keep using your note.
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT’s free plan, or an assistant without Skills:** Keep using the note on your phone. Paste it in, and you’ll get the same result.

<details markdown="1">
<summary>Using Claude? Here’s how to make the file</summary>

1. On your computer, make a new folder called `next-week`.
2. Paste all of this into Notepad. Save it in that folder, and name the file `SKILL.md`.

   ```markdown
   ---
   name: next-week
   description: Sort a batch of messages into a list for next week and write draft replies. Use when I paste several messages or say "Sort next week".
   ---

   1. Use three sections, one line per item: To answer, Date is fixed, Not settled yet.
   2. End each line with who sent it. If it came from my calendar, write "calendar". If something isn't clear, write "to confirm".
   3. If you have my calendar, check against it and point out any clashes. If you don't, say "Calendar not checked yet".
   4. Let me choose the times.
   5. For each item to answer, write a draft first. Two or three sentences is enough. For businesses and teachers, start with "Hi there," and end with "Thank you!" Don't say what I'm busy with. Don't send anything.
   ```

3. Compress the whole folder into a zip file.
4. In Claude, open Settings → Capabilities and check that Code execution is on. Newer screens call it Create and edit files. Skills need it to work.
5. Go to Customize → Skills. Press “+” → Create skill → Upload a skill, and upload the zip file. No Customize on the left? Go to Plugins and press Add → Upload plugin.

</details>

**③ Start two new chats, and run one test in each.** These are your **test cases**. The first should use the Skill, and the second shouldn’t. If you’re using a note, you can skip this step.

For the first test, paste all the new messages from Exercise 2 again. **Don’t paste the steps this time.** It should make the three sections by itself, with the names you wrote, and add drafts.

For the second test, ask about something unrelated.

```text
How many days does
milk keep in the fridge
after I open it?
```

It should just answer, without the three sections.

**If it doesn’t use the Skill when it should,** make the description clearer, or ask for the Skill by name. **If it uses the Skill when it shouldn’t,** the description is too broad.

<a id="skill-yours"></a>
## 🌱 Try it with your own task

**Start with how you write.** Pick two messages you’ve sent. Delete the names and anything private, then ask the assistant to take a look.

```text
Here are two messages
I've sent before:
(paste them here)

How do I usually start
and end a message?
Are my sentences
long or short?
Tell me
in three sentences.
```

If it’s right, add those three sentences to step 5. Do you write to friends and clients differently? You can write a separate rule for each.

**Then think about what else you could save.** Look for something you do three or more times a month, with much the same steps each time. It could be the weekly grocery shopping, asking for time off, or asking your landlord to fix something.

If someone shares a Skill with you, open it and read it before you use it. The assistant may do whatever it says.

## 🙋 Need help?

<details markdown="1">
<summary>Old details in the draft, the wrong Skill, or a failed upload?</summary>

- **The draft says you have to work late.** Add this line: “Copy only the style of my old messages. Don’t use anything that happened in them.”
- **It still tells people what you’re busy with.** Move “Don’t say what I’m busy with” to the very last line and try again.
- **It doesn’t use the Skill by itself.** Say “Use next-week to sort these”. In Gemini, you can type `/` and choose the Skill.
- **The upload to Claude fails.** Check that the folder and the `name` are both `next-week`. The file should be called `SKILL.md`, with no extra `.txt` at the end.
- **You want to change it.** Go back to where you saved it. You usually can’t get a Skill back after you delete it, so keep your note too.

</details>

## 📖 Want to know more? These are all free

Pick one.

<table align="center">
<thead><tr><th scope="col">You might wonder</th><th scope="col">Try this</th></tr></thead>
<tbody>
<tr><th scope="row">How do I write it so it’s used at the right time?</th><td>Official guide: <a href="https://support.claude.com/en/articles/12512198-how-to-create-custom-skills">How to create custom skills</a><br>It helps with other assistants too. Read the parts about the name and description first.</td></tr>
<tr><th scope="row">What else can an assistant do with my style?</th><td>GitHub: <a href="https://github.com/WenyuChiou/reply-like-me">Reply Like Me</a><br>Made by the author of this course. See how it picks old emails, then shows you a draft and asks first.</td></tr>
</tbody>
</table>

<small>Checked · 2026-12-31 UTC</small>

## 🎯 Curated projects

Come back to this table when you want to write more Skills. Stars are this course’s ratings. They show how helpful each one is for beginners.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Featured Skill resources" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col" nowrap>Good for</th><th scope="col" nowrap>Know first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Writing Skills</th><td><a href="https://github.com/anthropics/skills"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Anthropic Skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>You want to see what others save</td><td nowrap>Pick one folder and read its SKILL.md</td></tr>
<tr><td><a href="https://agentskills.io/">Agent Skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td nowrap>You want to take Skills to another assistant</td><td nowrap>Same format, stored in different places</td></tr>
</tbody>
</table>
</div>

<small>Based on official docs only. Not tested one by one with real accounts · 2026-12-31 UTC</small>

## ✅ Self-check before A4

- [ ] The draft to the dentist sounds like me. It doesn’t mention working late or what I’m busy with.
- [ ] I’ve saved “Sort next week” as a Skill or as a note on my phone.
- [ ] Another week’s messages still came out in three sections, with nothing from last week.
- [ ] It saw that basketball clashes with parents’ night. It also let me choose the time for the lesson.
- [ ] If I saved a Skill, I asked how long milk keeps, and the answer didn’t use three sections.

You’ve saved the steps, but you still have to remember to start. [In A4, it starts by itself on Sunday night](./A4-every-sunday.en.md). It still stops when it needs to ask you something.
