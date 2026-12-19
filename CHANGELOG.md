# Changelog

## Unreleased

- The 20–49 % and 50 %+ cells in the table are mixed with the text colour, so the numbers have enough contrast
  (at least 4.5:1) in the default light and dark theme.
- Live demo only: the cards keep their place while the demo loads, so the page no longer jumps (layout shift).

## 0.3.1 (2026-12-18)

- Documentation only (the card itself only gets the new version number): the README follows the same layout as the
  other projects of the-cyberspace (two rows of badges, one example dashboard, a short "See it in action" gallery).
  This release makes the new README visible in the Marketplace.
- README: the example resource URL for a manual installation uses the current version (`?v=0.3.1`).

## 0.3.0 (2026-12-17)

- New look, shared with the other cards of the-cyberspace (see `STYLE.md`): a header row with an icon (option
  `icon`), title and subtitle; the same spacing (16 px padding, 12 px between blocks); and the same loading, error
  and empty states (an icon and a short text below the header, a spinner while loading).
- One muted accent colour from the icon family (`#7A5C80` light, `#C2A7C7` dark), following the light or dark mode
  of Home Assistant. Override it with `--ensemble-plume-accent-color`. Everything else uses Home Assistant theme variables
  (spacing, radius, font sizes).
- Charts and legends in the shared style: 2 px lines, bands in the accent, the legend below the chart, buttons as
  outlined pills with the accent for the selected one.
- New test `tests/style.test.mjs` checks the shared style (CSS block, accent, header, states, card API).
- All views use the accent instead of a bright colour per view. The old per-view variables still work.
- The member count and update time moved into the header; the credits are in the footer.

## 0.2.1 (2026-12-14)

- Fix: on a narrow card (for example a phone, 390 px wide) the weekday names in the day strip were cut off
  ("woensd…"). The card now measures whether the names fit: it shows the full weekday name when there is room
  (desktop), a smaller font when that is enough, and otherwise the short form of your language ("wo", "Mi", "Wed",
  "mer."). The full name stays available as a tooltip. Checked in English, Dutch, German and French at 390 px and on
  a desktop: no cut-off names.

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
