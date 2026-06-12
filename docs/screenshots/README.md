# docs/screenshots/

This folder holds screenshots used in the README, INSTALL guide, and
any future documentation. Add images here and reference them with
relative Markdown links.

---

## Screenshots to add

The table below lists the screenshots that should be captured and what
each one should show. Filenames are the expected names so existing
Markdown references stay valid once the images are added.

| Filename | What to capture |
|---|---|
| `01-extensions-page.png` | Chrome `chrome://extensions` with **Developer mode** toggled ON and the "Load unpacked" button visible |
| `02-load-unpacked-dialog.png` | The file picker open with the `veo_unlimited/` folder selected (before clicking OK) |
| `03-extension-card.png` | The VEO Automation Unlimited card on the Extensions page showing version 3.2.0.0 and the enabled toggle |
| `04-pin-extension.png` | The Chrome toolbar puzzle-piece dropdown with VEO Automation Unlimited and the pin icon highlighted |
| `05-side-panel-empty.png` | The side panel open on a Google Flow tab before any batch is configured — shows the default UI with the teal accent |
| `06-side-panel-batch-config.png` | The side panel with a sample prompt list entered, concurrent prompts set to 3, and settings filled in |
| `07-side-panel-running.png` | A batch in progress — queue view with some prompts completed (green), some in-flight, and the progress indicator |
| `08-side-panel-complete.png` | A finished batch — all prompts showing completed status and the download summary |
| `09-edge-extensions-page.png` | Edge `edge://extensions` with Developer mode ON (for the Edge section of INSTALL.md) |
| `10-google-flow-with-panel.png` | Full browser window showing Google Flow on the left and the VEO side panel on the right, demonstrating the split view |

---

## Capture guidelines

- **Resolution:** capture at 1920×1080 or the equivalent scaled down to
  1280×800. Avoid retina/HiDPI screenshots unless you can save them at
  a 1× CSS pixel resolution — oversized images inflate repository size.
- **Format:** PNG for UI screenshots (lossless). Avoid JPEG.
- **Sensitive data:** blur or crop out any Google account names, email
  addresses, or personal prompt text before committing.
- **File size:** keep each screenshot under 500 KB. Use
  [oxipng](https://github.com/shssoichiro/oxipng) or
  [pngquant](https://pngquant.org) to crush them before committing:
  ```bash
  oxipng -o 4 docs/screenshots/*.png
  # or
  pngquant --quality=65-80 docs/screenshots/*.png
  ```
- **Naming:** use the `NN-kebab-case.png` convention so screenshots sort
  in the intended reading order.

---

## Referencing screenshots in Markdown

```markdown
![Chrome Extensions page with Developer mode enabled](../screenshots/01-extensions-page.png)
```

From the repo root (`README.md`, `INSTALL.md`):

```markdown
![Chrome Extensions page](docs/screenshots/01-extensions-page.png)
```
