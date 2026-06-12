# How VEO Automation Unlimited Works

A technical overview of the extension's architecture, key variables, and
the end-to-end automation flow on Google Flow.

---

## Architecture overview

The extension is a Manifest V3 Chrome extension with three layers:

```
┌─────────────────────────────────────────────────────────────┐
│  Side panel (Vue SPA)                                       │
│  src/ui/side-panel/index.html                               │
│  assets/index.html-CG-sYPl6.js   ← main UI bundle          │
│  assets/index-BdVqC9AG.css        ← Tailwind + PrimeVue     │
├─────────────────────────────────────────────────────────────┤
│  Content script (injected into labs.google)                 │
│  assets/index.ts-CjccIiMW.js     ← automation engine        │
├─────────────────────────────────────────────────────────────┤
│  Service worker (background)                                │
│  service-worker-loader.js                                   │
│  assets/index.ts-DoSGWp_j.js     ← background logic         │
└─────────────────────────────────────────────────────────────┘
```

Communication between layers uses the standard Chrome extension messaging
API (`chrome.runtime.sendMessage` / `chrome.runtime.onMessage`). The
content script cannot call the Chrome downloads or debugger API directly —
it sends messages to the service worker which executes those privileged
operations.

---

## Key files

| File | Role |
|---|---|
| `veo_unlimited/manifest.json` | Extension metadata, permissions, entry points |
| `assets/index.html-CG-sYPl6.js` | Vite-bundled Vue 3 app (side panel UI + state) |
| `assets/index.ts-CjccIiMW.js` | Content script injected at `document_end` on `labs.google/*` |
| `assets/index.ts-DoSGWp_j.js` | Service worker module |
| `assets/remoteConfig-CbIdrXch.js` | Fetches CSS selectors from the original author's config CDN |
| `assets/catchUploadFile.ts-DJwIizxX.js` | Intercepts file-input events for image-to-video uploads |
| `assets/index-BdVqC9AG.css` | Tailwind CSS + PrimeVue component styles |

---

## Key variables

### `fu` — pricing flag ref

```
Location: assets/index.html-CG-sYPl6.js
Type: Vue ref<boolean>
```

`fu` is a Vue reactive reference that holds whether the extension's
freemium pricing mode is active. It is written once at startup:

```js
// Original (reads from remote config)
t().then(t => { fu.value = t.isPricingEnabled });

// Fork patch (always false)
t().then(t => { fu.value = false });
```

`isPricingEnabled` is then a computed property:

```js
isPricingEnabled: computed(() => fu.value || isPro.value)
```

When `fu.value` is `false` and the user is not on the paid plan
(`isPro.value` is also `false`), `isPricingEnabled` is `false` and
all gating UI is skipped.

---

### `bu` — pricing/plan state store

```
Location: assets/index.html-CG-sYPl6.js
Type: Pinia store or reactive object
```

`bu` holds the broader plan/billing state including `isPro`. It is
populated from the same remote config call that sets `fu`. Because
`fu.value` is forced to `false` in this fork, the plan gate never
fires even if `bu` is populated with plan data.

---

### `isPricingEnabled`

The computed boolean that all UI components check before rendering
paywalled content. Its derivation is:

```
isPricingEnabled = fu.value || isPro.value
                = false    || false
                = false          ← with fork patches
```

Components that render upgrade modals, plan banners, or limit-reached
screens all guard with `v-if="isPricingEnabled"` (or equivalent).
With the flag always `false`, those branches never mount.

---

### `daily-prompt-count` / `usedToday`

```
Location: assets/index.html-CG-sYPl6.js
Storage key: chrome.storage.local
```

`usedToday` tracks how many prompts have been submitted today. The
original code loads it from `chrome.storage` at startup:

```js
usedToday = loadFromStorage();
```

The limit check is:

```js
if (usedToday >= limit) {
  // show "daily limit reached" UI, block generation
}
```

The fork patches `usedToday = 0`, so `0 >= limit` is always `false`.
A secondary fallback raises the `limit` constant from 10 to 9999.

---

### Settings store — `L` (Pinia reactive state)

The main Pinia store (`$o(...)`) holds all user-facing settings. Key
fields and their defaults in this fork:

| Field | Default | Description |
|---|---|---|
| `concurrentPrompts` | `3` | How many prompts are submitted in parallel |
| `outputCount` | `2` | Videos/images to generate per prompt |
| `promptDelaySecondsMin` | `20` | Min wait between prompt batches (seconds) |
| `promptDelaySecondsMax` | `30` | Max wait between prompt batches (seconds) |
| `maxRetries` | `10` | Retry attempts before marking a prompt as failed |
| `model` | `"Veo 3.1 - Lite"` | Default video generation model |
| `defaultMode` | `"textToVideo"` | Whether to start in text-to-video or image-to-video mode |

Settings are persisted to `chrome.storage.local` and reloaded on every
side panel open.

---

## Automation flow on Google Flow

### 1. Extension loads

When you navigate to `labs.google`, Chrome injects
`assets/index.ts-CjccIiMW.js` at `document_end`. The content script:

- Reads the remote config (selectors for Google Flow's DOM) from
  `assets/remoteConfig-CbIdrXch.js`
- Sets up a message listener for commands from the side panel

### 2. User configures a batch

In the side panel the user enters:
- A list of prompts (one per line, or uploaded as a CSV/text file)
- Concurrent prompts count, delay range, retry count, output count
- Model, aspect ratio, and quality settings

### 3. Batch is dispatched

On "Start", the side panel sends a `SET_BATCH` message to the content
script with a payload like:

```js
{
  payloads: [...],           // array of prompt objects
  groupId: "group-<ts>-<id>",
  concurrentPrompts: 3,
  promptDelaySecondsMin: 20,
  promptDelaySecondsMax: 30,
}
```

### 4. Content script queues and executes

The content script maintains an internal queue of batch groups. The
processing loop:

1. Checks `processedCount < totalCount` — stops when all done
2. Checks how many prompts are in-flight for this group:
   `in_flight.filter(t => t.id === group.id).length >= concurrentPrompts`
   If at or above the concurrency cap it waits 500 ms and retries.
3. Picks the next unprocessed prompt index (`G(group)`)
4. Injects the prompt text into the Google Flow input using the CSS
   selectors from the remote config
5. Clicks the submit button
6. Waits for the generation to complete (polling the DOM for the output
   element appearing)
7. If `autoDownload` is enabled, sends a `DOWNLOAD` message to the
   service worker, which calls `chrome.downloads.download()`
8. Increments `processedCount` and loops

### 5. Delay between prompts

After each submission the content script waits a random duration
between `promptDelaySecondsMin` and `promptDelaySecondsMax`. This
mimics human pacing and reduces the chance of Google Flow rate-limiting
the session.

### 6. Retries

If a prompt submission fails (the output element does not appear within
a timeout, or an error is detected in the DOM), the content script
retries up to `maxRetries` times before marking that prompt as
`"failed"` and reporting back to the side panel.

### 7. Auto-download

The service worker holds the `downloads` and `debugger` permissions.
When the content script detects a completed generation it sends a
`DOWNLOAD_VIDEO` or `DOWNLOAD_IMAGE` message containing the media URL
and target filename. The service worker calls:

```js
chrome.downloads.download({
  url: mediaUrl,
  filename: targetFilename,
  conflictAction: "uniquify",
});
```

The `debugger` permission is used to intercept network responses from
the Google Flow API to capture the full-resolution media URL before the
page's own download logic fires.

---

## Remote config

`assets/remoteConfig-CbIdrXch.js` fetches a JSON config from:

```
https://configs.kylenguyen.me
```

with a fallback to a Cloudflare Worker endpoint. This config provides
CSS selectors for Google Flow's UI elements (the prompt input, submit
button, output container, etc.). Because Google Flow's class names are
obfuscated and can change, externalising the selectors lets the original
author push selector updates without requiring a new extension release.

This fork does not modify the remote config mechanism. If the remote
config endpoint goes offline the extension falls back to hard-coded
selectors compiled into the bundle.

---

## Migration system

The settings store includes a `migrationVersion` field. On startup the
extension compares the stored `migrationVersion` against the current
version and runs any outstanding migration functions:

```js
const Jc = {
  1: t => { if (t.concurrentPrompts === 2) t.concurrentPrompts = 1 },
  2: t => { if (t.model === "Veo 3.1 - Fast") t.model = "Veo 3.1 - Lite" },
  // ...
};
```

This allows settings that were valid in an older version to be
automatically adjusted when the user updates.
