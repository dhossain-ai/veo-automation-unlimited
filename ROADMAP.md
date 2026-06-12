# Roadmap — VEO Automation Unlimited

Planned improvements for future releases. Items are roughly ordered by
priority; nothing here is a commitment or a timeline.

Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Near-term (v3.3)

### Prompt templates

Save and reuse prompt skeletons with named variables. Instead of typing
the same base prompt repeatedly, define a template like:

```
A {{style}} video of {{subject}} in {{setting}}, cinematic, 4K
```

and fill in the blanks from a dropdown or a CSV column when starting a
batch. Templates would be stored in `chrome.storage` and exportable as
JSON.

### Batch history

A log of every batch run, stored locally, showing:
- Start / end time
- Prompt list with per-prompt status (success / failed / skipped)
- Download paths for completed videos
- Retry counts

History would be viewable inside the side panel and exportable as CSV.

---

## Medium-term (v3.4)

### Improved side panel UI

The current UI is functional but dense. Planned improvements:
- Collapsible settings sections so advanced options don't crowd the
  primary workflow
- Visual progress bar for in-flight batches (generated / total /
  failed)
- Per-prompt status badges in the queue view
- Dark/light mode toggle that persists independently of OS preference

### Prompt CSV import improvements

The current CSV import expects a single column of prompts. Planned:
- Multi-column support (prompt, model, aspect ratio, output count per
  row)
- Column header auto-detection
- Row-by-row validation with error highlighting before the batch starts

### Pause and resume

Allow pausing a running batch mid-way (after the current in-flight
prompts finish) and resuming it later, even across page reloads. State
would be persisted to `chrome.storage`.

---

## Longer-term (v4.0+)

### Prompt queue editor

A drag-and-drop list for reordering prompts before a batch starts,
with inline editing and per-row settings overrides (e.g. give one
prompt a higher output count).

### Auto-patch workflow

Integration between the patch script and the GitHub Actions release
workflow so that when the original extension ships a new version, a
draft PR is automatically opened with the re-patched assets and a diff
of what changed upstream.

### Scheduled batches

Run a batch at a scheduled time (e.g. overnight) using the Chrome
Alarms API. The service worker would wake up, inject the content
script, and start generation without requiring the side panel to be
open.

### Multi-account support

Run batches across multiple signed-in Google accounts in separate
Chrome profiles, coordinated from a single control panel. This would
require inter-profile messaging via a native host or a shared
`chrome.storage` sync namespace.

---

## Won't do (scope boundaries)

- **Server-side proxy** — this fork intentionally stays entirely
  client-side with no external service dependency beyond the original
  remote config endpoint.
- **Firefox / Safari port** — Manifest V3 cross-browser work is out of
  scope for now.
- **Selling or monetising** — this fork is and will remain free and
  open-source under the MIT licence.
