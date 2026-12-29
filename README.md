# SERAPHIM digital business card

A static, mobile-first digital business card for George Michael Adames, Founder & Architect of SERAPHIM.

## Files

- `index.html`: the whole card page. CSS, the GA monogram, the starfield and the QR code are inline. No external fonts, scripts or network dependencies.
- `contact.vcf`: vCard downloaded by the "Save contact" button.
- `README.md`: this file.

## Hosting

Serve the folder as-is from any static host. `index.html` is the site root.

Deployments use the GitHub Actions Pages workflow. The workflow enables Pages
when necessary, verifies that `index.html` exists, uploads the repository as a
Pages artifact, and deploys that artifact to the `github-pages` environment.

## QR code

The inline QR code encodes `mailto:gbittheapple2nd188@mail.grokbot.com`.
