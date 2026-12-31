# A2 — Am I free that day?

> [繁體中文](./A2-check-calendar.md) | [简体中文](./A2-check-calendar.zh-Hans.md) | **English**

<!-- freshness: canonical=tracks/personal/A2-check-calendar.md; verified_on=2026-12-31; scope=calendar-connectors,permissions,free-plans; max_age_days=90 -->

> <a href="./A1-read-messages.en.md">← A1 Sort it out</a> · **Track A · Use a personal agent** · <a href="./A3-save-the-method.en.md">Next: A3 Save the method →</a>

The dentist needs an answer by Monday. Thursday at 3 p.m., or Friday at 10 a.m.?

In A1, the assistant suggested Friday morning, but it hadn’t seen your calendar. Here, you’ll paste your schedule first, then let the assistant look for itself. At the end, you’ll take back its access.

<table align="center">
<tbody>
<tr><th scope="row">Fri, 10:00 a.m.</th><td>Clashes with the client presentation</td></tr>
<tr><th scope="row">Thu, 3:00 p.m.</th><td>Pick up my kid at 4:00 p.m.<br>Don’t know how long the cleaning takes</td></tr>
<tr><th scope="row">Ask about instead</th><td>Friday after 2:00 p.m.</td></tr>
</tbody>
</table>

**Once you’ve checked your calendar, you’ll know these three things.** You can [start right away](#calendar-paste). Don’t want to connect an account yet? Do Exercise 1, then go on to A3.

## 📌 Learning goals

- Check your messages against your calendar and find the times that clash.
- Before you connect an account, find out what the assistant can see and change.
- Make sure it really looked at your calendar and didn’t guess.
- Take back the **permission** when you’re done, then check again.

![Top row, Thursday: cleaning at 3:00, pick up your kid at 4:00, and no way to tell if there’s enough time. Bottom row, Friday: the 10:00 cleaning clashes with the client presentation, and the afternoon is empty.](../../resources/diagrams/week-calendar.en.png)

## 🚪 Entry requirements

Finish [A1](./A1-read-messages.en.md) and have your “Next week list” ready.

For Exercises 2 and 3, you need Google Calendar and an assistant that can connect to it. [The table in A1](./A1-read-messages.en.md#choose-assistant) shows which ones can.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

- The three exercises take about 30 minutes. If you only do Exercise 1, 10 minutes is enough.
- You can try it on a free plan. You’ll send four or five messages in total.

</details>

## 🧩 Four core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col">Core term</th><th scope="col" width="32%">In plain words</th><th scope="col" width="32%">Here</th></tr></thead>
<tbody>
<tr><td><strong>Connector</strong></td><td>Lets the assistant see information in your other apps.</td><td>Connect Google Calendar, so you don’t have to paste. ChatGPT calls it an app or a plugin.</td></tr>
<tr><td><strong>Permission</strong></td><td>What you allow it to see and change.</td><td>This time it only needs to look, not change anything.</td></tr>
<tr><td><strong>Approval Gate</strong></td><td>It stops and asks you before it does something.</td><td>It can’t add an event until you say yes.</td></tr>
<tr><td><strong>Revoke</strong></td><td>Take back a permission you gave.</td><td>Disconnect after the exercise, then ask again to check.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

Read only the one for your assistant. It takes about five minutes.

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini:** <a href="https://support.google.com/gemini/answer/13695044?hl=en">Use & manage Connected Apps in Gemini</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude:** <a href="https://support.claude.com/en/articles/10166901-use-google-workspace-connectors">Use Google Workspace connectors</a>
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT:** <a href="https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt">Managing app permissions in ChatGPT</a>

## 🛠 Hands-on exercises

> **Safety tip:** Exercise 1 doesn’t need an account, and the events are made up. Exercise 2 connects to your own calendar, so read [these four things](#calendar-connect) before you connect.

Once again, imagine it’s Friday, January 8.

<a id="calendar-paste"></a>
### Exercise 1: Paste your schedule

**① Start a new chat, then copy and paste all of this.**

```text
Today is Friday,
January 8.
Here's my calendar
for next week:

Mon, Jan 11,
9:30–10:30 a.m.
Team meeting

Thu, Jan 14,
4:00–5:00 p.m.
Pick up my kid

Fri, Jan 15,
10:00–11:30 a.m.
Client presentation

The dentist can
move my cleaning to
Thu, Jan 14, 3:00 p.m.
or Fri, Jan 15,
10:00 a.m.

Which time clashes?
Is there enough time
for the other one?
If you can't tell,
tell me what's
still missing.
```

**② See what it says.**

- **Fri, 10:00 a.m.** This clashes with the client presentation. The time it suggested in A1 doesn’t work after all.
- **Thu, 3:00 p.m.** Nothing overlaps, but you have to be at school at 4 p.m. It should say two things are missing: how long the cleaning takes, and how far the school is from the dentist.

If it just says “Thursday works”, you can ask, “How do you know the cleaning will be done within an hour?”

**③ Neither time is easy, so ask about another one.** The presentation ends at 11:30. That leaves time for lunch, so after 2 p.m. should work better.

```text
What about Fri, Jan 15,
after 2:00 p.m.?
```

It’ll say you have nothing planned then. **An empty calendar doesn’t always mean you’re free.** Think about whether you forgot to add something.

If you didn’t, open your “Next week list” and find the dentist line. Add “ask about Fri, Jan 15, after 2:00 p.m.” In A3, you’ll use it to reply to the dentist.

<a id="calendar-connect"></a>
### Exercise 2: Let it look for itself

If you only check now and then, pasting is fine. If you check every week, you can let the assistant look for itself.

Is there anything in your calendar you don’t want it to see? Stop after Exercise 1. If you’d still like to try, use a spare Google account and add the practice events there.

**① First, add three made-up events to Google Calendar.** Set the year to **2027**. Start each name with “Practice” so they’re easy to delete later.

<table align="center">
<thead><tr><th scope="col">Event name</th><th scope="col">Date and time</th></tr></thead>
<tbody>
<tr><th scope="row">Practice: Team meeting</th><td>Jan 11, 9:30–10:30 a.m.</td></tr>
<tr><th scope="row">Practice: Pick up my kid</th><td>Jan 14, 4:00–5:00 p.m.</td></tr>
<tr><th scope="row">Practice: Client presentation, Room B</th><td>Jan 15, 10:00–11:30 a.m.</td></tr>
</tbody>
</table>

<!-- connector-safety:start -->
**② Before you connect, check four things:**

1. **What can it see?** It may see your whole calendar, not just these three events.
2. **Where does it go?** The company behind your assistant will process what it reads.
3. **What can it change?** Some assistants can add or delete events. If there’s an “Always ask” option, choose it. That gives you an **Approval Gate**.
4. **How do you take it back?** Find the “Disconnect” button first, then connect.
<!-- connector-safety:end -->

**③ Find the place to connect.**

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini:** Menu → Customize → Connectors → Add
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude:** “+” in the chat box → Connectors → Manage connectors
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT:** Settings → Plugins, then look for Google Calendar

Using a different assistant, or can’t find the button? See [where to find each assistant’s settings](../../resources/personal-assistant-reference.en.md#product-settings).

**④ Start a new chat, and don’t paste your schedule this time.** The old chat already has the answer, so you couldn’t tell whether it really looked.

```text
Please look at my
calendar for January 14
and January 15, 2027.

The dentist can
move my cleaning to
Thu, Jan 14, 3:00 p.m.
or Fri, Jan 15,
10:00 a.m.

Which time clashes?
Tell me the name
of that event, and when
it starts and ends.
Only look. Don't add
or change anything.
```

**⑤ Does it mention “Room B”?** That’s written only in your calendar, and you never told the assistant. If it knows, it really looked.

<a id="calendar-revoke"></a>
### Exercise 3: Take back the permission

**① Disconnect.** Go back to the place where you connected. When you take back a permission like this, you **revoke** it.

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini:** Connectors → More options → Disconnect
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude:** Connectors → Google Calendar → Disconnect
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT:** Settings → Plugins → choose the app → disconnect the account

**② Start another new chat and paste the same prompt from Exercise 2.** This time, it should say it can’t see your calendar.

**③ Does it still know about “Room B”?** It may have found that in an old chat or in its memory. Delete the chat from Exercise 2, then try again in a new one. If it still knows, open the settings and see what’s saved in its memory.

**Taking back the permission only stops it from looking again.** What it has already read may still be in your chat. Claude’s help page says you have to delete that chat to delete what it read.

Keep the three practice events for now. You’ll use them once more in A4.

<a id="calendar-yours"></a>
## 🌱 Try it with your own task

Start with something where it only looks, such as finding a free afternoon. This time it’ll see your real schedule. Go through the four things again, then connect the way you did in Exercise 2.

```text
Please look at my
calendar for this week.
Which afternoons
have two free
hours in a row?
Just tell me the times.
Don't add
or change anything.
```

Check the answer against the calendar on your phone. If you were just trying it out, remember to disconnect afterward.

If it gets everything right for several weeks, you could let it add events for you. **Have it ask you first, every time.**

Work and school calendars often include the names of coworkers and clients. Ask the person in charge whether you can connect yours to an outside AI.

## 🙋 Need help?

<details markdown="1">
<summary>Can’t find the button, no events showing, or the times are hours off?</summary>

- **You can’t find Connectors.** Update the app first, or sign in from a browser on a computer. Still not there? Your account may not have it yet. Pasting your schedule, as in Exercise 1, works fine.
- **It says it can’t see any events.** Check that the practice events are in 2027. Also check that they’re in the same Google account.
- **The times are off by several hours.** Tell it which time zone to use, such as “I’m in Taipei. Please use that time zone.” Then check the time zone in your calendar settings.
- **It wants to add or delete an event.** Say no first. Then tell it again, “Only look. Don’t change anything.”
- **You use the iPhone calendar.** If your events don’t sync to Google Calendar, the assistant can’t see them. Pasting the text is the quickest way.

</details>

## 📖 Want to know more? These are all free

Pick one.

<table align="center">
<thead><tr><th scope="col">You might wonder</th><th scope="col">Try this</th></tr></thead>
<tbody>
<tr><th scope="row">What are the risks of connecting an account?</th><td>Course: <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/06-building-trustworthy-agents/README.md">Microsoft: Building Trustworthy AI Agents</a><br>Start with “Understanding Threats”. You can skip the code.</td></tr>
<tr><th scope="row">Can I let people see only whether I’m busy?</th><td>Official help: <a href="https://support.google.com/calendar/answer/37082?hl=en">Google Calendar sharing settings</a><br>When you share your calendar, you can show when you’re free or busy without saying what you’re doing.</td></tr>
</tbody>
</table>

<small>Checked · 2026-12-31 UTC</small>

<a id="calendar-privacy"></a>

## 🎯 Curated projects

Come back to this table when you want to connect your own account. Stars are this course’s ratings. They show how helpful each one is for beginners.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Featured connectors and permission guides" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col" nowrap>Good for</th><th scope="col" nowrap>Know first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Connectors</th><td><a href="https://help.openai.com/en/articles/11487775-connectors-in"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> Apps in ChatGPT</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>You want to know what it can look up or change</td><td nowrap>Depends on your plan and region</td></tr>
<tr><td><a href="https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Connectors in Claude</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td nowrap>You want to know how to connect and disconnect</td><td nowrap>Covers Claude only</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Privacy</th><td><a href="https://support.google.com/gemini/answer/13594961?hl=en"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini Apps Privacy Hub</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>You want to know how long chats are kept, and who sees them</td><td nowrap>Don’t connect anything you want to keep private</td></tr>
</tbody>
</table>
</div>

<small>Based on official docs only. Not tested one by one with real accounts · 2026-12-31 UTC</small>

## ✅ Self-check before A3

- [ ] I know what clashes with Friday at 10 a.m. I can also say what’s still missing for Thursday at 3 p.m.
- [ ] In my “Next week list”, the dentist line now says to ask about Friday after 2 p.m.
- [ ] If I connected my calendar, the assistant could tell me the presentation is in “Room B”.
- [ ] If I connected my calendar, I’ve disconnected it. I also checked in a new chat that the assistant can’t see it anymore.

The dentist is still waiting for your reply. If the assistant writes it, will it mention picking up your kid and the client presentation? [In A3, you’ll reply in your own voice and save the method](./A3-save-the-method.en.md).
