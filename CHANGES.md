# Patch Notes — VEO Automation Unlimited

This is a community fork of the original VEO Automation extension.
The changes below were applied to the bundled assets to remove the
freemium paywall while preserving all automation functionality.

---

## Patch 1 — Pricing gate disabled (`isPricingEnabled = false`)

**File:** `veo_unlimited/assets/index.html-CG-sYPl6.js`

The original extension gates certain features behind a paid "Max plan"
subscription. The remote config flag that enables pricing (`isPricingEnabled`)
is computed as `fu.value || isPro.value`. The patched bundle forces
`fu.value` to `false` unconditionally:

```js
// Original (fetches remote flag, may enable paywall)
t().then(t => { fu.value = t.isPricingEnabled });

// Patched
t().then(t => { fu.value = false });
```

With `isPricingEnabled` always returning `false`, the login modal,
upgrade prompts, and plan banners are never rendered.

---

## Patch 2 — Daily usage counter forced to zero

**File:** `veo_unlimited/assets/index.html-CG-sYPl6.js`

The free tier limits users to 10 prompts per day via a `usedToday`
counter. The patched bundle hard-wires the counter to `0` so the
limit check (`usedToday >= limit`) never triggers:

```js
// Original
usedToday = loadFromStorage();

// Patched
usedToday = 0;
```

---

## Patch 3 — Rebrand (this repo)

Author references replaced with "the original author", extension name
updated to "VEO Automation Unlimited", pricing page links neutralized.
See git history for the full diff.
