# Changelog

## 0.2.0 (2026-12-14)

- The card now has its own repository, so it can be installed from the Marketplace as a **Dashboard** and the
  integration repository has one category. Until version 0.1.3 the card was bundled with the
  [Ensemble plume integration](https://github.com/the-cyberspace/ha-ensemble-plume), which loaded it
  automatically. From integration 0.2.0 on, install the card separately (see the README). The history of the card
  file was kept.
- The card file is published as a release asset, `ensemble-plume-card.js`.
- The live demo moved here: <https://the-cyberspace.github.io/ensemble-plume-card/>.
- New icon in the calm style of the integration icon: the same fan of forecast lines, inside a card frame.
- `scripts/build.py` checks the version, the data credits, that the card makes no network requests, that no private
  addresses or local paths are in the file, and the translations (`scripts/check_i18n.py`).
- No changes to how the card looks or works. The card still needs the **Plume updated** sensor of the integration.
