# Site structure

- `/` introduces Fletcher Galeano.
- `/about/` explains Operational Entropy and links to frameworks and investigation methods.
- `/insights/` lists publications.
- `/contact/` provides Fletcher’s email address.
- `/services/focused-operational-investigations/operational-stack-review/` remains
  the canonical URL for Operational Stack Review. The shorter legacy URL also
  continues to forward to it.

Retired HTML routes forward to relevant public pages using a static refresh
and a fallback link. Keep these routes out of the sitemap. GitHub Pages skips
repository-only material listed in `_config.yml`, including the former
information packets and commercial PDFs.

When adding a public page, use `section/page-name/index.html`, root-relative
links, canonical and sharing metadata, and a sitemap entry.
