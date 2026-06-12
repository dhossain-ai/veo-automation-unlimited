# Installation Guide — VEO Automation Unlimited

This guide walks you through loading the extension as an unpacked extension
in Chrome and Edge. No account or web store required.

---

## Prerequisites

- Google Chrome 120+ **or** Microsoft Edge 120+
- The `veo_unlimited/` folder from this repository (download the ZIP or clone with git)

---

## Chrome — Step-by-step

### Step 1 — Open the Extensions page

Navigate to `chrome://extensions` in the address bar, or go to:

> **Menu (⋮) → Extensions → Manage Extensions**

### Step 2 — Enable Developer Mode

In the top-right corner of the Extensions page, toggle **Developer mode** ON.

```
┌─────────────────────────────────────┐
│  Extensions          Developer mode │
│                              [  ●  ]│
└─────────────────────────────────────┘
```

Once enabled, three new buttons appear at the top-left:

- **Load unpacked**
- Pack extension
- Update

### Step 3 — Load the unpacked folder

Click **Load unpacked**, then navigate to and select the `veo_unlimited/`
folder inside this repository. Do **not** select the root of the repo —
select the folder that contains `manifest.json`.

```
veo-automation-unlimited/
└── veo_unlimited/          ← select this folder
    ├── manifest.json
    ├── src/
    └── assets/
```

### Step 4 — Confirm the extension is loaded

You should see a new card labelled **VEO Automation Unlimited** on the
Extensions page. The version shown should be `3.2.0.0`.

### Step 5 — Pin the extension (optional but recommended)

Click the puzzle-piece icon in the toolbar, find **VEO Automation
Unlimited**, and click the pin icon so the side-panel button is always
visible.

### Step 6 — Open Google Flow and activate the side panel

1. Go to `https://labs.google/fx/tools/flow`
2. Click the VEO Automation Unlimited icon in the toolbar
3. The side panel opens on the right side of the browser window

---

## Microsoft Edge — Step-by-step

### Step 1 — Open the Extensions page

Navigate to `edge://extensions` in the address bar, or go to:

> **Menu (…) → Extensions → Manage Extensions**

### Step 2 — Enable Developer Mode

On the left sidebar, toggle **Developer mode** ON.

```
┌────────────────────────────┐
│ Developer mode             │
│ [  ●  ]                    │
└────────────────────────────┘
```

### Step 3 — Load the unpacked folder

Click **Load unpacked** and select the `veo_unlimited/` folder (the one
that contains `manifest.json`).

### Step 4 — Confirm and pin

Same as Chrome steps 4–6 above. Navigate to `labs.google` and open the
side panel.

---

## Updating the extension

When a new version is released:

1. Replace the `veo_unlimited/` folder with the updated one
2. Go to `chrome://extensions` (or `edge://extensions`)
3. Click the **refresh** icon on the VEO Automation Unlimited card
4. Hard-refresh the Google Flow tab (`Ctrl+Shift+R`)

---

## Troubleshooting

### Extension not appearing after "Load unpacked"

- Make sure you selected the `veo_unlimited/` folder, not the repository root
- The selected folder must contain a valid `manifest.json` at its top level
- Check the Extensions page for a red error badge on the card and click **Errors** for details

### Side panel does not open

- Confirm the content script is active: open DevTools (`F12`) on the Google
  Flow tab and check the **Console** for errors from the extension
- Make sure the URL is exactly `labs.google` — the extension only injects
  on `*://labs.google/*`
- Try disabling and re-enabling the extension from the Extensions page

### "This extension is not from the Chrome Web Store" banner

This warning appears because the extension is loaded unpacked (sideloaded).
It is expected and safe to dismiss. Chrome may show it each time the
browser starts — this is a Chrome policy for developer-mode extensions, not
a security issue with this extension.

### Extension disappears after browser restart (Chrome)

Chrome disables sideloaded extensions on launch in some configurations. To
keep it enabled permanently:

1. Go to `chrome://extensions`
2. Find the extension card and toggle it back ON
3. Alternatively, use a Chrome profile dedicated to development

### "Manifest version 2 is deprecated" warning (Edge only)

This extension uses Manifest V3 and should not trigger this warning. If you
see it, confirm you selected the correct `veo_unlimited/` folder.

### Automation does not start / prompts are not submitted

- Reload the Google Flow page after installing or updating the extension
- Open the side panel and check that the concurrent prompts setting is
  at least 1
- Verify your Google account is signed in to `labs.google`

---

## Removing the extension

1. Go to `chrome://extensions` or `edge://extensions`
2. Find **VEO Automation Unlimited** and click **Remove**
3. Confirm the removal

Your browser storage for the extension (saved settings) is deleted
automatically when the extension is removed.
