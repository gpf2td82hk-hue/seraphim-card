# SERAPHIM digital business card

A static, mobile-first digital business card for George Michael Adames, Founder & Architect of SERAPHIM.

## Files

- `index.html`: the whole card page. CSS, the GA monogram, the starfield and the QR code are inline. No external fonts, scripts or network dependencies.
- `lore/index.html`: interactive lore archive with standalone chapter links.
- `lore/chapters/`: individual chapter pages with shared responsive styling.
- `tests/check_site.py`: checks that internal links resolve and pages declare responsive layouts.
- `contact.vcf`: vCard downloaded by the "Save contact" button.
- `README.md`: this file.

## Hosting

Serve the folder as-is from any static host. `index.html` is the site root.

The GitHub Actions workflow validates links and responsive layout requirements
on pull requests and pushes. After validation, pushes to `main` upload the site
and deploy it to the `github-pages` environment. New chapter HTML pages are
included in that upload automatically. GitHub Pages must first be enabled once
in repository Settings > Pages with the source set to GitHub Actions; the
workflow token cannot change that repository setting.

## QR code

The inline QR code encodes `mailto:gbittheapple2nd188@mail.grokbot.com`.
