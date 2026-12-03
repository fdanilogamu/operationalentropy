# Site structure

- `/` introduces Fletcher Galeano and points to the Index and its five pillars.
- `/about/` covers operational forensics, the Index, and OEI history.
- `/site-navigation/` preserves the guided routes and the exploration directory.
- `/practitioner-development/` documents practitioner competencies and assessment
  design. `/roles-required-for-application/` explains the two roles.
- `/services/focused-operational-investigations/` groups the five methods.
  The Operational Stack Review keeps its canonical and legacy URLs.
- `/entropy-compatible-hiring/` documents the applied hiring framework and prototype.
- `/resources/information-packet/` groups reference pages and links to the
  methodology FAQ and supporting articles.
- `/contact/` provides Fletcher’s email address.

Retired commercial routes use a static refresh and a fallback link. Keep them
out of the sitemap. GitHub Pages excludes repository-only materials via
`_config.yml`, including the retired pricing brochure and diagnosis intake checklist.
The Information Packet links to the four public reference PDFs in `info/`.

When adding a public page, use root-relative links, canonical and sharing
metadata, and a sitemap entry.
