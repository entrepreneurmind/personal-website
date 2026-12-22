# blog-source

Automatisch gespiegelt aus Yanniks AgentOS (`Persönliche Website Resources`). Nicht hier bearbeiten.

- `source/de`, `source/en`: Artikel als Markdown, Front Matter mit `date` (Originaldatum) und `release` (Erscheinungstag)
- `assets/`: Titel- und Erklärvisuals (WebP) und OG-Bilder je Artikel
- `tools/build_blog.py`: Generator

Die Action `.github/workflows/blog-release.yml` auf `main` baut täglich mit `--prod --today <Datum>` nur die Artikel,
deren `release` erreicht ist, und committet ausschliesslich `blog/`, `en/blog/`, `assets/blog/` und `sitemap.xml`.
