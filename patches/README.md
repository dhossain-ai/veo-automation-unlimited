# patches/

This folder contains tooling to re-apply the VEO Automation Unlimited
fork patches to a new upstream release. Use it whenever the original
extension updates and you want to merge the new bundle.

---

## Quick start

```bash
# 1. Download / unzip the new upstream extension into a temporary folder
#    (e.g. from the Chrome Web Store or the original author's repo)

# 2. Run the patch script against that folder
python patches/remove_limit.py path/to/original-extension/

# 3. Copy the patched assets into veo_unlimited/ and commit
```

---

## What each patch does

### Patch 1 — Pricing gate disabled (`isPricingEnabled = false`)

**File:** `assets/index.html-CG-sYPl6.js`

The original extension calls a remote config endpoint
(`configs.kylenguyen.me`) and stores the returned `isPricingEnabled`
flag in the reactive ref `fu`. When `fu.value` is `true`, the app
renders a login modal, upgrade banners, and plan-gating UI.

**What the patch does:** replaces `fu.value = t.isPricingEnabled` with
`fu.value = false` (minified: `!1`) so the pricing flag is always
`false` regardless of what the remote config returns.

**Why:** The paywall check is `isPricingEnabled: () => fu.value || isPro.value`.
Forcing `fu.value` to `false` collapses the computed to `false` as long
as the user is not on the paid plan, which prevents any gating UI from
mounting.

---

### Patch 2 — Daily usage counter forced to zero

**File:** `assets/index.html-CG-sYPl6.js`

The free tier limits users to 10 prompts per day. The counter
(`usedToday`) is persisted in `chrome.storage` and loaded at startup
via `loadFromStorage()`. The gating check is:

```js
if (usedToday >= limit) { /* show limit reached UI */ }
```

**What the patch does:** replaces `usedToday = loadFromStorage()` with
`usedToday = 0` so the counter is always zero when the extension loads.

**Why:** Zeroing the counter means `usedToday >= limit` is always
`false`, so the limit-reached UI never appears and generation is never
blocked.

---

### Patch 3 — Hard-coded daily limit raised to 9999

**File:** `assets/index.html-CG-sYPl6.js`

A fallback hard-coded limit (`dailyLimit = 10` or `limit = 10`) is
used when the remote config is unreachable.

**What the patch does:** replaces the literal `10` with `9999`.

**Why:** Secondary safeguard. If a future bundle update re-introduces
the `loadFromStorage()` call, the raised ceiling means automation still
runs for at least ~9999 prompts before blocking.

---

### Patch 4 — Default `maxRetries` raised to 10

**File:** `assets/index.html-CG-sYPl6.js`

The Pinia store that holds user settings initialises `maxRetries` to a
low value (3–5 in the original). When automation encounters a transient
error (slow render, network blip, Google Flow UI change), it retries up
to `maxRetries` times before marking a prompt as failed.

**What the patch does:** sets `maxRetries: 10` in the store default and
reset function.

**Why:** Google Flow can be slow to respond, especially with video
generation. More retries means fewer spurious failures during a long
batch run.

---

### Patch 5 — Concurrent prompt options expanded (8, 10, 12)

**File:** `assets/index.ts-CjccIiMW.js`

The original content script offers concurrent-prompt values of 1–6.
The selector is built from a hard-coded options array.

**What the patch does:** appends `{value:8}, {value:10}, {value:12}`
to the options array.

**Why:** Power users with stable connections benefit from higher
concurrency. The values are additive — existing users who chose 1–6
are unaffected.

---

## How to apply patches to a new upstream release

### Step 1 — Obtain the new upstream bundle

Download the `.crx` file from the Chrome Web Store or clone the
original author's repository. If you have the `.crx`, rename it to
`.zip` and unzip it.

### Step 2 — Identify changed files

```bash
diff -rq original-ext/ veo_unlimited/
```

Pay attention to files in `assets/` — these are the Vite-bundled
outputs that change with every upstream release (they include a
content-hash in the filename).

### Step 3 — Update filenames in the patch script

If the upstream renamed their bundle files (the hash in the filename
changes), update the `"file"` keys in `PATCHES` inside
`patches/remove_limit.py` to match the new names.

### Step 4 — Run the script

```bash
python patches/remove_limit.py path/to/new-upstream-ext/
```

The script prints a ✓ or ✗ for each patch. If a pattern is not found,
the bundle structure changed — inspect the diff and update the regex
in the corresponding `PATCHES` entry.

### Step 5 — Copy and commit

Copy the patched `assets/` files into `veo_unlimited/assets/` and
update `manifest.json` with the new upstream version (then increment
our fork version). Commit with a message that references the upstream
version being merged.

---

## Pattern matching notes

All patterns in `remove_limit.py` target **minified** code. Minifiers
can change variable names between versions (e.g. `fu` might become
`gu`). If a patch fails, search the new bundle for the surrounding
logic described in "What the patch does" above and update the regex
accordingly.
