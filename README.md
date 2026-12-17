# ckanext-sociest-theme

Modern, accessible Bootstrap 5 theme for **CKAN 2.11+** portals with built-in polish for **ODKN v0.3** (`ckanext-odkn`), **OpenAPI / Swagger UI** (`ckanext-openapi`), and **GeoView**.

## Features

- WCAG AA contrast design tokens (`:root` CSS custom properties and `@layer` cascade architecture)
- Responsive fluid typography (`clamp()`, `text-wrap: balance/pretty`) and Forced Colors / reduced-motion support
- Enhanced homepage hero with capability badges and quick-access cards (Datasets, Organizations, OpenAPI, ODKN Discovery)
- Safe template helpers (`h.sociest_plugin_enabled`) so optional plugins degrade gracefully
- Native CKAN 2.11 `webassets.yml` asset pipeline (no legacy Fanstatic)

## Installation

```bash
git clone https://github.com/andres-chirinos/ckanext-sociest-theme.git
cd ckanext-sociest-theme
pip install -e .
```

Add `sociest_theme` to `ckan.plugins` in `ckan.ini` (before `openapi` so `openapi`'s navigation tab extends cleanly):

```ini
ckan.plugins = ... sociest_theme openapi ...
```

## License

Apache-2.0
