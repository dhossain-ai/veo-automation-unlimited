# Contributing to VEO Automation Unlimited

Thanks for your interest in improving this fork. Contributions are welcome —
whether that is a bug report, a patch update for a new upstream release, a
documentation fix, or a feature addition.

---

## Ways to contribute

| Type | Where to start |
|---|---|
| Bug report | Open a GitHub issue (see below) |
| New upstream release | Follow the patching workflow in `patches/README.md` |
| Documentation | Edit Markdown files and open a PR |
| Feature / behaviour change | Open an issue first to discuss, then PR |

---

## Reporting issues

Open an issue on the GitHub repository and include:

1. **Extension version** — visible on `chrome://extensions` or in
   `veo_unlimited/manifest.json`
2. **Browser and version** — e.g. Chrome 126.0.6478.114
3. **Steps to reproduce** — what you did, what you expected, what happened
4. **Console errors** — open DevTools on the Google Flow tab (`F12 → Console`),
   copy any red error lines
5. **Screenshot** — if the issue is visual, a screenshot helps enormously

Please search existing issues before opening a new one.

---

## Setting up locally

No build step is needed — the extension ships pre-bundled.

```bash
git clone https://github.com/<your-fork>/veo-automation-unlimited
cd veo-automation-unlimited
```

Load `veo_unlimited/` as an unpacked extension in Chrome
(see [INSTALL.md](INSTALL.md) for the full walkthrough).

---

## Patching workflow (new upstream release)

When the original author ships a new version:

1. Download the new upstream extension (unzip the `.crx` as a `.zip`)
2. Read `patches/README.md` for the full process
3. Update filename references in `patches/remove_limit.py` if asset
   hashes changed
4. Run the script:
   ```bash
   python patches/remove_limit.py path/to/new-upstream/
   ```
5. Copy the patched assets into `veo_unlimited/assets/`
6. Bump the version in `veo_unlimited/manifest.json`
7. Update `CHANGES.md` with any new patches or changes
8. Open a pull request

---

## Pull request guidelines

- **One concern per PR** — a PR that patches a new upstream release should
  not also refactor documentation
- **Describe what changed and why** — include the upstream version you merged
  from, any new patterns you had to reverse-engineer, and how you tested it
- **Test before opening** — load the patched extension locally, run a small
  batch on Google Flow, and confirm no console errors
- **Keep commit messages clear** — use the imperative mood and reference the
  upstream version where applicable

---

## Code style

There is no TypeScript or Vue source in this repository — only pre-bundled
assets. For Python scripts in `patches/`:

- Follow PEP 8
- Keep functions small and single-purpose
- Add a one-line comment only when the *why* is non-obvious

For Markdown:

- Use ATX headings (`##`, not underlines)
- Wrap lines at 80 characters where practical
- Use fenced code blocks with a language tag

---

## Licence

By contributing you agree that your changes will be released under the same
[MIT Licence](LICENSE) that covers this repository.
