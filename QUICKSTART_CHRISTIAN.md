# Quickstart — Christian

> **Shortcut:** you have Claude Code — you can paste this entire file into a
> session and just say "walk me through this." It'll do the fiddly parts with
> you, including fixing any JSON typos that blank the page.

Same 10-minute path as everyone else, with one extra step at the front: you
need a GitHub account. No worries — it's free and takes about 3 minutes. No
installing anything on your computer for any of this.

## 0. Make a GitHub account (3 min) — start here
Go to https://github.com/signup.

- Sign up with whichever email you prefer — a GitHub account is yours, and you
  can add or change emails on it later.
- Pick a username (this becomes part of your board's web address, e.g.
  `https://<username>.github.io/...`, so pick something you're happy to share).
- Verify the email, and you're in. Free plan is all you need.

## 1. Copy the template (1 min)
Go to https://github.com/LucasWillett/ai-in-action-starter and click the green
**"Use this template" → "Create a new repository"**.

- **Owner:** your new account
- **Repository name:** `ai-in-action` (or anything you like)
- **Visibility:** **Public** (required for free GitHub Pages)

Click **Create repository**.

## 2. Turn on GitHub Pages (2 min)
In your new repo: **Settings → Pages**.

- **Source:** Deploy from a branch
- **Branch:** `main`, folder `/ (root)`
- **Save**

Wait a minute or two. Your board goes live at
**`https://<your-username>.github.io/ai-in-action`**.

## 3. Make it yours (2 min)
In the repo, click **`data.json`**, then the **pencil (✏️)** to edit it right in
the browser. Change the `meta` block:

```json
"meta": {
  "title": "AI in Action",
  "owner": "Christian Staley",
  "initials": "CS",
  "subtitle": "My automation wins",
  "lastUpdated": "2026-07-14T00:00:00Z",
  "links": []
}
```

Scroll down, click **Commit changes**. Refresh your page — there you are.

## 4. Add your first real project (5 min)
Still in `data.json`, replace the first sample project (`ticket-tagger`) with
something you actually built. Keep its exact shape, change the words. The
**README** walks through every field ("How to add a project"), but quickly:

- `status`: `production` if it's live right now
- `verification`: `estimated` is a totally fine place to start
- `timeSaved.weeklyMinutes`: honest napkin math (minutes × times per week)
- `timeSaved.calculation`: spell out the math so it's auditable

Delete the samples you don't need. **Commit changes.** Refresh. Shipped.

## Two rules before you commit
1. **It's public.** No customer names in a bad light, no personnel/review stuff,
   no security or strategy internals. Unsure? Leave it off, ask in #lego-builders.
2. **Be honest.** An `estimated` badge beats a fake `measured`. Retire dead
   projects proudly — the graveyard is what makes the board trustworthy.

The growth chart is the one optional extra — see **"About the chart"** in the
README when you're ready. The board looks great without it.

Ping the crew in #lego-builders when you're live. 🎉
