---
applyTo: "app/static/**"
---
# Web UI guidelines

- Vanilla HTML/CSS/JS only – no frameworks, bundlers or CDNs.
- Render user-controlled data with `textContent` or `document.createElement`, never `innerHTML`.
- Keep it accessible: labelled inputs, `aria-live` for dynamic results, visible focus states,
  sufficient colour contrast.
- Brand colour is `--brand` (DutchFreight orange); reuse the existing CSS variables.
