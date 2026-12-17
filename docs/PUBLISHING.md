# Publishing (static site)

Local HTML works without a server. For a **bookmarkable URL** (and email links), publish the same files to static hosting.

## Option A — GitHub Pages

1. Initialize git in `ai-weekly-digest` and push to GitHub.
2. In repository **Settings → Pages**, set source to branch `main`, folder **`/site`** OR deploy the whole repo with editions copied under `site/editions/` (simplest: symlink or build step—manual copy is fine for v1).

**Practical v1 layout for Pages**

- Copy or merge so the public URL serves both `index.html` and `../editions/` paths. Current links use `../editions/` from `site/`—works if the **repository root** is published, not only `/site`:

  - Pages source: **`/` (root)** on `main`
  - Open `https://<user>.github.io/<repo>/site/index.html`

Alternatively, change links to keep `/site` as docroot and place editions inside `site/editions/` (future refactor).

3. After deploy, set in `editions/YYYY-Www/manifest.json`:

   `"public_url": "https://<host>/editions/YYYY-Www/index.html"`

## Option B — Grok Build / origin

Use the `share` or `new-repo` Cursor skills to create a remote, push this folder, enable static hosting if available.

## Option C — Netlify / Cloudflare Pages

Connect the repo; publish directory = repository root or `site` per your link structure.

---

Nothing in the generation skill must change—only `manifest.json` `public_url` and optional CI upload step.