# Hutchbook website

Public product website only. The Windows application source, local QA notes and users' herd books do not belong in this repository.

- English: `docs/`. Deutsch: `docs/de/`.
- Landing, tutorial, support and privacy. The legal link points to the studio’s existing Impressum.
- The printed layouts are cropped from Hutchbook PDF exports using synthetic test records. The Windows tutorial screenshot shows an isolated demo book. Nothing is an illustration of a feature the app does not have.
- The Microsoft Store listing is described as in preparation until its public URL is verified.

Generate and verify: `python3 tools/build.py && python3 tools/check_site.py`.
Preview: `python3 -m http.server 8837 --bind 127.0.0.1 --directory docs`.

For GitHub Pages use branch `main`, folder `/docs`, and the account's existing domain arrangement. Do not set another CNAME. After deployment verify direct, anonymous HTTPS access to `/Hutchbook/privacy.html`, `/Hutchbook/de/privacy.html` and both support URLs before using them in the Store. Do not publish Windows installers here.
