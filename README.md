# VEO Automation Unlimited

A community fork of the original VEO Automation Chrome extension, with the freemium paywall removed and sensible defaults improved.

Batch-generate videos and images on [Google Flow](https://labs.google/flow) using VEO and Nano Banana — all from a side panel in Chrome.

---

## What this fork does differently

| Feature | Original | This fork |
|---|---|---|
| Pricing gate | Enabled (requires $3/month Max plan) | Disabled |
| Daily prompt limit | 10/day for free users | Effectively unlimited (9999) |
| Max retries on failure | 3–5 | 10 |
| Concurrent prompts options | 1–6 | 1–6, 8, 10, 12 |
| Author branding | Truong Nguyen / kylenguyen.me | Removed |

See [CHANGES.md](CHANGES.md) for the technical details of each patch.

---

## Install (Chrome — Load Unpacked)

1. Download or clone this repository.
2. Open Chrome and go to `chrome://extensions/`.
3. Enable **Developer mode** (toggle in the top-right corner).
4. Click **Load unpacked**.
5. Select the `veo_unlimited/` folder inside this repository.
6. The extension icon will appear in your toolbar. Pin it if you like.

> **Note:** Because this is loaded unpacked (not from the Chrome Web Store), Chrome may show a warning on startup. Click **Keep** or dismiss it — the extension is safe to use.

---

## Usage

1. Navigate to [labs.google/flow](https://labs.google/flow).
2. Click the extension icon or open the side panel.
3. Paste your prompts, configure concurrent count and retry settings, and start the batch run.
4. Videos and images are auto-downloaded to your configured folder.

---

## Screenshots

_Screenshots coming soon — contributions welcome._

---

## Credits

Original extension by **Truong Nguyen** (kylenguyen.me). This fork makes the tool freely available by removing the subscription requirement. All automation logic, UI, and core functionality remain the work of the original author.

---

## License

MIT — see [LICENSE](LICENSE).
