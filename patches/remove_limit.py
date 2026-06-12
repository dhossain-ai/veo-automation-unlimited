#!/usr/bin/env python3
"""
remove_limit.py — Patch script for VEO Automation Unlimited fork

Applies all freemium-removal patches to a fresh copy of the original
VEO Automation extension bundle. Run this whenever a new upstream version
is released and the bundled assets need to be re-patched.

Usage:
    python patches/remove_limit.py <path-to-extension-root>

    <path-to-extension-root> is the folder that contains manifest.json,
    i.e. the folder you would load via "Load unpacked" in Chrome.

Example:
    python patches/remove_limit.py ./veo_unlimited

The script edits files in-place. Make a backup before running or work
inside a git repo so you can diff / revert.
"""

import sys
import re
import shutil
from pathlib import Path

# ── Colour helpers ────────────────────────────────────────────────────────────

GREEN  = "\033[32m"
YELLOW = "\033[33m"
RED    = "\033[31m"
RESET  = "\033[0m"

def ok(msg):   print(f"{GREEN}  ✓ {msg}{RESET}")
def warn(msg): print(f"{YELLOW}  ! {msg}{RESET}")
def fail(msg): print(f"{RED}  ✗ {msg}{RESET}")


# ── Patch definitions ─────────────────────────────────────────────────────────

PATCHES = [
    # ------------------------------------------------------------------
    # Patch 1 — Disable the isPricingEnabled gate
    #
    # The original extension fetches a remote config flag and writes it
    # to the reactive `fu` ref. If the flag is true, paywall UI renders.
    # We hard-wire it to false (!1 is the minified form of false).
    # ------------------------------------------------------------------
    {
        "name": "Patch 1 — Disable pricing gate (isPricingEnabled = false)",
        "file": "assets/index.html-CG-sYPl6.js",
        "mode": "regex",
        "pattern": r"(t\(\)\.then\(t\s*=>\s*\{)\s*fu\.value\s*=\s*t\.isPricingEnabled\s*(\})",
        "replacement": r"\1fu.value=!1\2",
        "expected_count": 1,
    },

    # ------------------------------------------------------------------
    # Patch 2 — Hard-wire the daily usage counter to zero
    #
    # usedToday is loaded from chrome.storage on startup. Setting it to
    # 0 unconditionally means the check (usedToday >= limit) never fires.
    # ------------------------------------------------------------------
    {
        "name": "Patch 2 — Force daily usage counter to zero",
        "file": "assets/index.html-CG-sYPl6.js",
        "mode": "regex",
        "pattern": r"usedToday\s*=\s*loadFromStorage\s*\(\s*\)",
        "replacement": "usedToday=0",
        "expected_count": 1,
    },

    # ------------------------------------------------------------------
    # Patch 3 — Raise the hard-coded daily limit fallback
    #
    # Even with the counter zeroed, the limit variable itself is still
    # evaluated. Raising it to 9999 acts as a secondary safeguard in
    # case a future bundle update re-introduces the storage load.
    # ------------------------------------------------------------------
    {
        "name": "Patch 3 — Raise hard-coded daily limit fallback to 9999",
        "file": "assets/index.html-CG-sYPl6.js",
        "mode": "regex",
        "pattern": r"((?:dailyLimit|limit)\s*=\s*)10\b",
        "replacement": r"\g<1>9999",
        "expected_count": None,  # may appear 0 or more times depending on version
    },

    # ------------------------------------------------------------------
    # Patch 4 — Raise maxRetries default from 3/5 to 10
    #
    # The store initialises maxRetries to a low value. Raising it makes
    # automation more resilient to transient Google Flow errors.
    # ------------------------------------------------------------------
    {
        "name": "Patch 4 — Raise default maxRetries to 10",
        "file": "assets/index.html-CG-sYPl6.js",
        "mode": "regex",
        "pattern": r"(migrationVersion:\d+,defaultMode:[^,]+,[^,]+,concurrentPrompts:\d+,outputCount:\d+,promptDelaySecondsMin:\d+,promptDelaySecondsMax:\d+,model:[^,]+,defaultVideoOption:[^,]+,defaultImageOption:[^,]+,imageToVideoMaxImagesPerPrompt:\d+,componentsToVideoMaxImagesPerPrompt:\d+,imageToImageMaxImagesPerPrompt:\d+,maxRetries:)\d+",
        "replacement": r"\g<1>10",
        "expected_count": 1,
    },

    # ------------------------------------------------------------------
    # Patch 5 — Expand concurrent prompt options
    #
    # The original content script caps the concurrent-prompts selector
    # at 6. We add extra options (8, 10, 12) for power users.
    # ------------------------------------------------------------------
    {
        "name": "Patch 5 — Add concurrency options 8, 10, 12",
        "file": "assets/index.ts-CjccIiMW.js",
        "mode": "literal",
        # Match the tail of the original options array (1-6 only) and
        # append the extra values. Adjust the literal string below if
        # the upstream bundle changes.
        "pattern": "{value:5,label:\"5\"},{value:6,label:\"6\"}]",
        "replacement": "{value:5,label:\"5\"},{value:6,label:\"6\"},{value:8,label:\"8\"},{value:10,label:\"10\"},{value:12,label:\"12\"}]",
        "expected_count": 1,
    },
]


# ── Core logic ────────────────────────────────────────────────────────────────

def apply_patch(root: Path, patch: dict) -> bool:
    """Apply a single patch dict. Returns True on success."""
    target = root / patch["file"]
    if not target.exists():
        fail(f"{patch['name']}: file not found — {target}")
        return False

    original = target.read_text(encoding="utf-8")

    if patch["mode"] == "regex":
        new_content, n = re.subn(patch["pattern"], patch["replacement"], original)
    else:  # literal
        pattern = patch["pattern"]
        replacement = patch["replacement"]
        n = original.count(pattern)
        new_content = original.replace(pattern, replacement)

    expected = patch.get("expected_count")
    if expected is not None and n != expected:
        if n == 0:
            fail(f"{patch['name']}: pattern not found — the bundle may have changed")
            return False
        else:
            warn(f"{patch['name']}: replaced {n} occurrence(s), expected {expected} — review the result")

    if new_content == original:
        warn(f"{patch['name']}: no change made (already patched or pattern mismatch)")
        return True  # treat as non-fatal

    target.write_text(new_content, encoding="utf-8")
    ok(f"{patch['name']}: applied ({n} replacement(s))")
    return True


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)

    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        fail(f"Not a directory: {root}")
        sys.exit(1)

    manifest = root / "manifest.json"
    if not manifest.exists():
        fail(f"manifest.json not found in {root} — are you pointing at the right folder?")
        sys.exit(1)

    print(f"\nPatching extension at: {root}\n")

    success = True
    for patch in PATCHES:
        if not apply_patch(root, patch):
            success = False

    print()
    if success:
        print(f"{GREEN}All patches applied successfully.{RESET}")
        print("Reload the extension in chrome://extensions and hard-refresh Google Flow.")
    else:
        print(f"{RED}One or more patches failed. Check output above.{RESET}")
        sys.exit(1)


if __name__ == "__main__":
    main()
