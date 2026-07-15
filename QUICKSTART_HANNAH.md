# Quickstart — Hannah

> **Shortcut:** you have Claude Code — you can paste this entire file into a
> session and just say "walk me through this." It'll do the fiddly parts with
> you, including fixing any JSON typos that blank the page.

You've already got GitHub (`hholbrook711`), so you're a few clicks from a live
board. Should take about 10 minutes. No installing anything.

## 1. Copy the template (1 min)
Go to https://github.com/LucasWillett/ai-in-action-starter and click the green
**"Use this template" → "Create a new repository"**.

- **Owner:** your account (`hholbrook711`)
- **Repository name:** `ai-in-action` (or anything you like)
- **Visibility:** **Public** (required for free GitHub Pages)

Click **Create repository**.

## 2. Turn on GitHub Pages (2 min)
In your new repo: **Settings → Pages**.

- **Source:** Deploy from a branch
- **Branch:** `main`, folder `/ (root)`
- **Save**

Wait a minute or two. Your board will be live at:
**`https://hholbrook711.github.io/ai-in-action`**
(swap in whatever you named the repo)

## 3. Make it yours (2 min)
In the repo, click **`data.json`**, then the **pencil (✏️)** to edit in the
browser. Change the `meta` block:

```json
"meta": {
  "title": "AI in Action",
  "owner": "Hannah Holbrook",
  "initials": "HH",
  "subtitle": "My automation wins",
  "lastUpdated": "2026-07-14T00:00:00Z",
  "links": []
}
```

Scroll down and click **Commit changes**. Refresh your page — that's you up top.

## 4. Add your first real project (5 min)
Still in `data.json`, find the sample projects. Replace the first one
(`ticket-tagger`) with something you actually built. Copy its shape exactly and
change the words. The fields are explained in the **README** ("How to add a
project"), but the short version:

- `status`: `production` if it's running now
- `verification`: `estimated` is totally fine to start
- `timeSaved.weeklyMinutes`: your honest napkin math (minutes × times per week)
- `timeSaved.calculation`: write the math out so it's auditable

Delete the sample projects you don't need. **Commit changes.** Refresh. Done.

## Two rules before you commit
1. **It's public.** No customer names in a bad light, no personnel/review stuff,
   no security or strategy internals. Unsure? Leave it off, ask in #lego-builders.
2. **Be honest.** `estimated` beats a fake `measured`. Retire dead projects
   proudly — the graveyard is what makes the board believable.

Want the growth chart to fill in? That's the one optional step — see
**"About the chart"** in the README. The board works fine without it.

Ping Lucas in #lego-builders when it's live. 🎉
