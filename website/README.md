# NODVEX Website

The website is a static, dependency-free Arabic site built for GitHub Pages.

## Local preview

```bash
python3 -m http.server 8080 --directory website
```

Open `http://127.0.0.1:8080`.

## Files

- `index.html`: product landing page
- `download.html`: release and desktop download page
- `docs.html`: installation, API, security, testing, and deployment guide
- `about.html`: project vision, roadmap, license, and contribution
- `404.html`: GitHub Pages not-found page
- `assets/styles.css`: responsive visual system
- `assets/main.js`: navigation and reveal interactions

The GitHub Pages workflow is `.github/workflows/pages.yml`.
