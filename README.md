# AI-in-Action Board — Starter Kit

Your own public scoreboard for the automations you build. One page, hosted free
on GitHub Pages, that shows what you shipped, how much time it saves, and — this
is the good part — an honest chart that goes up and to the right as you keep
building.

**See it live:** Lucas's board is the worked example →
https://lucaswillett.github.io/ai-in-action

**Grab the template:** https://github.com/LucasWillett/ai-in-action-starter

No build step. No framework. No `npm install`. It's one HTML file that reads one
JSON file. If you can edit a text file, you can run this. Promise.

---

## The 10-minute setup (no computer tooling required)

You don't need to install anything or clone anything. You can do the whole thing
in the browser.

1. **Use this template.** Go to the
   [template repo](https://github.com/LucasWillett/ai-in-action-starter) and
   click the green **"Use this template" → "Create a new repository"** button.
2. **Name your repo.** Anything you like — `ai-in-action`, `my-wins`, whatever.
   Make sure it's **Public** (Pages needs that on free accounts).
3. **Turn on Pages.** In your new repo: **Settings → Pages →** under "Build and
   deployment," set **Source: Deploy from a branch**, **Branch: `main` / `root`**,
   then **Save**. Wait a minute or two. Your board goes live at
   `https://<your-username>.github.io/<your-repo-name>`.
4. **Make it yours.** Open `data.json` in the repo, click the little **pencil
   (✏️) icon** to edit it right in the browser, change the `meta` block to your
   name, and hit **Commit changes**. Refresh your page. That's you.

That's the whole thing. You just shipped a live website. Nothing but net.

> Want the chart to look right? The line comes from a helper script,
> `recompute_series.py`. You don't *need* it to launch — a fresh board just shows
> a flat line until you run it once. When you're ready, see
> **"About the chart"** near the bottom.

---

## The honesty rules (this is the whole point)

Anyone can put a big number on a webpage. What makes these boards worth looking
at is that **the numbers are honest**. Two systems keep them that way.

### 1. The status lifecycle — retire things proudly

Every project has a `status`. Pick the true one:

| status      | means                                                        |
|-------------|--------------------------------------------------------------|
| `production`| live and running right now (this is what the headline counts)|
| `paused`    | temporarily off                                              |
| `dormant`   | quietly stopped, might come back                             |
| `on-demand` | you run it when you need it, not on a schedule               |
| `completed` | a one-time job that's done                                   |
| `retired`   | you turned it off for good                                   |

The big "hours saved weekly" number **only counts `production`**. Retired and
one-time projects don't inflate it — but they **stay visible** in the
"One-Time Wins, Paused & Retired" section down the page. That graveyard is a
feature, not an embarrassment. It's proof you actually build and actually tell
the truth about what's still running.

### 2. The verification badge — say how sure you are

Every time-saved claim wears a badge:

- **measured** — you have real data. You counted it. Airtight.
- **usage-verified** — you can see it's being used (logs, runs), even if you
  haven't nailed the exact minutes.
- **estimated** — a reasonable back-of-napkin guess.

**An honest `estimated` beats a fake `measured` every single time.** Nobody's
grading you on precision. They're grading you on trust. Put the real badge on.

### 3. The public-page rule (read this one twice)

**These boards are public. Anyone with the link can see them.** So:

> No customer names in a negative context. No personnel or performance-review
> content. No security or incident internals. No confidential business strategy.
> **When in doubt, leave it off and ask in #lego-builders.**

`validate.py` will warn you if it spots words that usually don't belong on a
public page — but the judgment is yours. If you're not sure, it doesn't go on
the board. Easy.

---

## How to add a project

Open `data.json`, copy an existing project block, and edit it. Here's an
annotated one so you know what each field does:

```jsonc
{
  "id": "ticket-tagger",              // unique slug, no spaces
  "publish": true,                    // set false to hide without deleting
  "name": "Ticket Tagger",            // shows as the card title
  "tagline": "Tagged before a human opens it",  // one punchy line
  "status": "production",             // see the status table above
  "date": "2026-03",                  // YYYY-MM you shipped it
  "verification": "estimated",        // measured | usage-verified | estimated
  "unattended": true,                 // true = runs 24/7 (feeds "Running 24/7")
  "icon": "🏷️",                       // any emoji — it's the card's face
  "description": "What it does, in plain English.",
  "impact": [                         // 2–4 bullets of what changed
    "Tickets arrive pre-sorted",
    "Agents skip manual triage"
  ],
  "timeSaved": {
    "weeklyMinutes": 100,             // minutes saved per week WHILE ACTIVE
    "activeFrom": "2026-03-01",       // when it started saving time (YYYY-MM-DD)
    // "activeUntil": "2026-05-15",   // add this the day you retire it
    // "oneTimeMinutes": 600,         // use INSTEAD of weeklyMinutes for one-shot jobs
    "calculation": "~2 min × ~50 tickets/wk = ~100 min/wk. Estimated from volume."
  },
  "tech": ["Python", "Zendesk API", "Claude", "cron"]  // your stack, as tags
}
```

The `calculation` string is where you show your work — write it so a skeptic
could check your math. That one line is what turns "trust me" into "here's why."

Then run `python3 recompute_series.py` (or just let the flat line ride until you
do), commit, and you're done.

---

## FAQ

**How do I estimate time saved without lying?**
Do the honest napkin math: *(minutes the task used to take) × (how often it
happens)*. Write that exact sentence in the `calculation` field. Round down when
unsure — an underclaim you can defend beats an overclaim you can't. Then slap the
`estimated` badge on it and move on. That's not cheating; that's the whole game.

**What if my thing died / I stopped using it?**
Retire it — proudly. Change its `status` to `retired` and add `activeUntil` with
the date it stopped. It drops out of your headline number but stays on the board
in the history section. The graveyard is the credibility feature: a board with
*only* wins reads like marketing; a board that shows what you turned off reads
like the truth. Keep your dead projects. They're doing work.

**Do I need to know how to code?**
Nope. Editing `data.json` is filling in blanks. The two `.py` scripts are
optional quality-of-life helpers you can run later (or never). v1 launches
entirely from the browser.

**My page is blank / not updating.**
Give Pages a couple minutes after you save settings or commit. Then hard-refresh
(Cmd/Ctrl+Shift+R). If it's still blank, run `python3 validate.py` — a typo in
`data.json` (a stray comma is the classic) will stop the whole page from loading.

**Can I change the colors / layout?**
Go for it — it's your `index.html`. But you don't have to. It looks good out of
the box, and shipping beats polishing.

---

## About the chart (optional, do it whenever)

The cumulative-hours line and the milestone checkmarks are **generated** from
your projects' `timeSaved` windows by `recompute_series.py`. Each project adds
its weekly rate only between its `activeFrom` and `activeUntil` — so when you
retire something, the line flattens there. That honesty is baked in.

To regenerate after adding or retiring a project:

```bash
python3 recompute_series.py
```

Open `recompute_series.py` once and set `SERIES_START` to the month of your
earliest project. Commit the updated `data.json`. Done. (No Python handy? The
board still works — the line just stays flat until someone runs it.)

---

## What's in this kit

| file                    | what it's for                                          |
|-------------------------|--------------------------------------------------------|
| `index.html`            | the whole front end — one file, no build step          |
| `data.json`             | your content — the only file you edit day to day       |
| `recompute_series.py`   | regenerates the chart from your project windows        |
| `validate.py`           | checks your `data.json` before you push                |
| `QUICKSTART_HANNAH.md`  | Hannah's ~10-min path                                  |
| `QUICKSTART_CHRISTIAN.md`| Christian's path (starts with making a GitHub account)|

Build something, put it on the board, tell the truth about it. That's it.
