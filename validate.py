#!/usr/bin/env python3
"""validate.py — sanity-check your data.json before you push.

Run it:   python3 validate.py            (checks ./data.json)
          python3 validate.py other.json (checks a file you name)

What it does:
  - confirms the file is valid JSON
  - checks each project has the required fields
  - checks status + verification are spelled from the allowed set
  - makes sure production projects declare a weeklyMinutes rate
  - WARNS if your public page mentions words that usually shouldn't be public

Exit code 0 = safe to publish (warnings are fine). Exit code 1 = fix these first.
Stdlib only — no pip install, nothing to set up.
"""
import json
import os
import sys

# The six canonical statuses (plus the two "still-building" ones the page renders live).
VALID_STATUS = {
    "production", "paused", "dormant", "on-demand", "completed", "retired",
    "development", "draft",
}
VALID_VERIFICATION = {"measured", "usage-verified", "estimated"}
REQUIRED_FIELDS = ["id", "name", "tagline", "status", "description", "impact", "tech", "icon"]

# Words that usually don't belong on a PUBLIC page. Not a ban — a nudge to look.
RISKY_WORDS = ["customer", "churn", "security", "incident", "salary", "review"]

GREEN, YELLOW, RED, RESET = "\033[92m", "\033[93m", "\033[91m", "\033[0m"


def collect_text(project):
    """Every human-readable string in a project, for the risky-word scan."""
    bits = [project.get("name", ""), project.get("tagline", ""), project.get("description", "")]
    bits += project.get("impact", []) or []
    ts = project.get("timeSaved") or {}
    bits.append(ts.get("calculation", ""))
    return " ".join(str(b) for b in bits).lower()


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data.json"
    if not os.path.exists(path):
        print(f"{RED}✗ Can't find {path}. Run this from your project folder.{RESET}")
        return 1

    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"{RED}✗ {path} isn't valid JSON: {e}{RESET}")
        print("  Tip: a stray comma or missing quote is the usual culprit. "
              "Paste it into jsonlint.com if you're stuck.")
        return 1

    errors, warnings = [], []

    if not isinstance(data.get("meta"), dict):
        errors.append("Missing a 'meta' block (title, owner, initials, subtitle).")

    projects = data.get("projects")
    if not isinstance(projects, list) or not projects:
        errors.append("No 'projects' array — add at least one project.")
        projects = []

    seen_ids = set()
    for i, p in enumerate(projects):
        who = p.get("name") or p.get("id") or f"project #{i + 1}"

        for field in REQUIRED_FIELDS:
            if not p.get(field):
                errors.append(f"[{who}] missing required field '{field}'.")

        pid = p.get("id")
        if pid in seen_ids:
            errors.append(f"[{who}] duplicate id '{pid}' — each project needs a unique id.")
        seen_ids.add(pid)

        status = p.get("status")
        if status and status not in VALID_STATUS:
            errors.append(f"[{who}] status '{status}' isn't valid. "
                          f"Use one of: {', '.join(sorted(VALID_STATUS))}.")

        verification = p.get("verification")
        if verification and verification not in VALID_VERIFICATION:
            errors.append(f"[{who}] verification '{verification}' isn't valid. "
                          f"Use one of: {', '.join(sorted(VALID_VERIFICATION))}.")

        ts = p.get("timeSaved") or {}
        if status == "production":
            if "weeklyMinutes" not in ts:
                errors.append(f"[{who}] is 'production' but has no timeSaved.weeklyMinutes — "
                              "production projects need a weekly rate (it feeds the headline stat).")
            if p.get("timeSaved") and not verification:
                warnings.append(f"[{who}] claims time saved but has no verification badge. "
                                "Add measured / usage-verified / estimated.")

        for word in RISKY_WORDS:
            if word in collect_text(p):
                warnings.append(f"[{who}] mentions '{word}' — double-check this is OK on a PUBLIC page.")

    for a in data.get("activity", []) or []:
        text = str(a.get("event", "")).lower()
        for word in RISKY_WORDS:
            if word in text:
                warnings.append(f"[activity] mentions '{word}' — double-check this is OK on a PUBLIC page.")

    print(f"\nChecked {path} — {len(projects)} project(s).\n")

    for w in warnings:
        print(f"{YELLOW}⚠ {w}{RESET}")
    for e in errors:
        print(f"{RED}✗ {e}{RESET}")

    if errors:
        print(f"\n{RED}Found {len(errors)} thing(s) to fix before publishing.{RESET}\n")
        return 1

    if warnings:
        print(f"\n{GREEN}✓ Looks good.{RESET} {len(warnings)} warning(s) above — "
              "just eyeball them, then you're clear to publish.\n")
    else:
        print(f"\n{GREEN}✓ All clear — safe to publish.{RESET}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
