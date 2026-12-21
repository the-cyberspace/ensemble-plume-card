# Ensemble plume card

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/icon-dark.png">
  <img src="docs/images/icon-light.png" alt="Ensemble plume card icon: a fan of forecast lines inside a card frame" width="96">
</picture>

[![Marketplace: moved to ha-ensemble-plume](https://img.shields.io/badge/Marketplace-moved%20to%20ha--ensemble--plume-lightgrey)](https://github.com/the-cyberspace/ha-ensemble-plume)
[![Latest release](https://img.shields.io/github/v/release/the-cyberspace/ensemble-plume-card?label=release)](https://github.com/the-cyberspace/ensemble-plume-card/releases/latest)
[![Minimum Home Assistant version (from hacs.json)](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fthe-cyberspace%2Fensemble-plume-card%2Fmain%2Fhacs.json&query=%24.homeassistant&label=Home%20Assistant&prefix=%E2%89%A5%20&color=41BDF5&logo=homeassistant&logoColor=white)](https://github.com/the-cyberspace/ensemble-plume-card/blob/main/hacs.json)
[![Validate workflow status](https://img.shields.io/github/actions/workflow/status/the-cyberspace/ensemble-plume-card/validate.yml?branch=main&label=validate)](https://github.com/the-cyberspace/ensemble-plume-card/actions/workflows/validate.yml)
[![Licence](https://img.shields.io/github/license/the-cyberspace/ensemble-plume-card?label=licence)](https://github.com/the-cyberspace/ensemble-plume-card/blob/main/LICENSE)
[![Live demo on GitHub Pages](https://img.shields.io/badge/live%20demo-GitHub%20Pages-2ea44f?logo=github)](https://the-cyberspace.github.io/ensemble-plume-card/)

[![GitHub stars](https://img.shields.io/github/stars/the-cyberspace/ensemble-plume-card?style=flat&label=stars)](https://github.com/the-cyberspace/ensemble-plume-card/stargazers)
[![Downloads of all releases](https://img.shields.io/github/downloads/the-cyberspace/ensemble-plume-card/total?label=downloads)](https://github.com/the-cyberspace/ensemble-plume-card/releases)
[![Last commit](https://img.shields.io/github/last-commit/the-cyberspace/ensemble-plume-card?label=last%20commit)](https://github.com/the-cyberspace/ensemble-plume-card/commits/main)
[![Open issues](https://img.shields.io/github/issues/the-cyberspace/ensemble-plume-card?label=open%20issues)](https://github.com/the-cyberspace/ensemble-plume-card/issues)

> [!IMPORTANT]
> **This card has moved into the [Ensemble plume integration](https://github.com/the-cyberspace/ha-ensemble-plume).**
> Since [ha-ensemble-plume v0.3.0](https://github.com/the-cyberspace/ha-ensemble-plume/releases/tag/v0.3.0) the
> integration ships the card itself and adds it as a dashboard resource, so one install gives you both. This
> repository is archived and gets no more updates. If you installed this card separately, you can remove it in the
> Marketplace after updating the integration; your dashboards keep working (`type: custom:ensemble-plume-card`).
> The [live demo](https://the-cyberspace.github.io/ensemble-plume-card/) stays online.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/temperature-and-gusts-dark.png">
  <img alt="Ensemble plume card for a public demo location (Utrecht city centre): temperature and wind gusts as a median line with the 50 % and 90 % bands for 10 days, with a day strip, in the shared card style" src="docs/images/temperature-and-gusts-light.png">
</picture>

*Example dashboard: temperature and wind gusts for a public demo location (Utrecht city centre) as a median line
with the 50 % and 90 % bands for 10 days, with a day strip. Weather data by [Open-Meteo.com](https://open-meteo.com/), CC BY 4.0.*

**See it in action.** Screenshot from a clean Home Assistant 2026.12 test instance, with a public demo location:
the visual card editor with a live preview. The card appears in **Add card** as **Ensemble plume**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/card-editor-dark.png">
  <img alt="The visual card editor in Home Assistant: plume sensor, title, icon, view, days and the display switches, with a live preview" src="docs/images/card-editor-light.png" width="560">
</picture>

> **Try it live in your browser (no install required):** the [live demo](https://the-cyberspace.github.io/ensemble-plume-card/)
> runs the real card with synthetic sample data (not a forecast), in light and dark mode, with a simple card editor.

A Home Assistant dashboard card for the [Ensemble plume integration](https://github.com/the-cyberspace/ha-ensemble-plume),
which turns the **ECMWF IFS ensemble (51 members, 15 days)** into a weather plume. The card shows:

- **Fan charts** for temperature, precipitation and wind gusts: the median plus the band in which 50 % and 90 % of
  the members fall. A narrow fan means a confident forecast; a wide fan means anything can happen.
- **A day strip** with a weather icon, the maximum and minimum temperature and the rain chance per day.
- **A table** with 15 days of chances (rain, frost, snow, storm gusts, thunderstorm risk, slippery roads), sunshine
  and the spread of the members.
- **The Dunkelflaute view** (when that option of the integration is on): the chance of a dark, windless day.

The card draws its own SVG charts, follows your theme (light and dark) and has a visual editor. It makes no network
requests: the integration fetches the data and the card only reads one sensor.

## Installation

The card needs the **Ensemble plume integration** (version 0.2.0 or later): install and set up that first, see
[its README](https://github.com/the-cyberspace/ha-ensemble-plume#installation).

[![Open your Home Assistant instance and open this repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=the-cyberspace&repository=ensemble-plume-card&category=plugin)

### Home Assistant Marketplace

1. Open **Settings → Marketplace**, search for **Ensemble plume card** and install it.
   Until it is listed in the Marketplace catalog, add it from its link: select **Add from link** (top
   right), paste `https://github.com/the-cyberspace/ensemble-plume-card` and select **Add**. The type is detected automatically. Adding from a
   link asks you to connect a GitHub account to the Marketplace first (you enter a one-time code on GitHub).
   The first time you open the Marketplace, it asks you to confirm that you understand the risks of community content.
2. The Marketplace adds the dashboard resource for you. Reload the browser.

### Manual

1. Download `ensemble-plume-card.js` from the [latest release](https://github.com/the-cyberspace/ensemble-plume-card/releases/latest).
2. Copy it to `<config>/www/ensemble-plume-card.js`.
3. Add a dashboard resource (Settings → Dashboards → ⋮ → Resources). Change the version after `?v=` with every update,
   so browsers load the new file:

```yaml
url: /local/ensemble-plume-card.js?v=0.3.1
type: module
```

### Coming from integration 0.1.x

Up to version 0.1.3 the integration bundled this card and loaded it automatically. From integration 0.2.0 on it no
longer does: install the card as above. Your dashboards keep working unchanged, the card type stays
`custom:ensemble-plume-card`. The integration shows a repair message once after the update as a reminder.

## Configuration

The card appears in **Add card** as **Ensemble plume**. Pick the **Plume updated** sensor; the rest is optional.

```yaml
type: custom:ensemble-plume-card
entity: sensor.ensemble_plume_plume_updated
view: temperature        # temperature, precipitation, gusts, days, dunkelflaute
days: 10                 # 1-15
show_tabs: true          # buttons to switch views
show_strip: true         # weather icon, max/min and rain chance per day
title: Plume             # empty string: no title
language: nl             # en, nl, de, fr; default: your Home Assistant language
```

| Option | Default | Description |
|---|---|---|
| `entity` | the first plume sensor found | The **Plume updated** sensor of the integration (see below). |
| `view` | `temperature` | `temperature`, `precipitation`, `gusts`, `days` or `dunkelflaute`. |
| `days` | `10` | Number of days to show, 1–15 (the integration fetches up to 15). |
| `show_tabs` | `true` | Buttons to switch between the views. The Dunkelflaute button only appears when that option of the integration is on. |
| `show_strip` | `true` | Day strip under the charts. |
| `title` | the card name in your language | Card title. Use `""` to hide the header row. |
| `icon` | `mdi:chart-bell-curve` | Icon in the header. |
| `language` | Home Assistant language | `en`, `nl`, `de` or `fr`. |

Colours follow your theme; see [Look and theming](#look-and-theming).
The credit line ("Weather data by Open-Meteo.com", licence link) is required by the data licence; keep it visible,
also in screenshots.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/days-table-dark.png">
  <img alt="Table view for 15 days: daily maximum and minimum, precipitation, the chances of rain, frost, snow, storm, thunder and slippery roads, and sunshine hours" src="docs/images/days-table-light.png">
</picture>

*The `days` view. The card images on this page show a real forecast for a public location (Utrecht city centre,
52.1° N 5.1° E) from 13 December 2026. Weather data by [Open-Meteo.com](https://open-meteo.com/), CC BY 4.0.*

## What the card needs from the integration

The card reads **one entity**: the **Plume updated** sensor that the Ensemble plume integration creates for each
location (a diagnostic `timestamp` sensor, for example `sensor.ensemble_plume_plume_updated`). The card editor only
offers sensors of that integration. Without `entity`, the card takes the first sensor that has the attributes below.

| Attribute | Type | Used for |
|---|---|---|
| state | ISO timestamp | "updated …" under the card: time of the last fetch. |
| `plume_version` | number | Format version of the tables (currently `1`); also how the card finds the sensor. |
| `members` | number | "51 members" under the card. |
| `days` | list | One entry per day, see below. Day strip, table and Dunkelflaute view. |
| `series` | object | Fan charts, see below. |
| `dunkelflaute` | boolean | Whether the Dunkelflaute option is on (shows the view and the table column). |
| `dunkelflaute_threshold` | number (%) | Threshold line in the Dunkelflaute view. |
| `attribution_url` | URL | Link of the data credit. |
| `model` | text | Name of the weather model (not shown). |

Each entry in `days` has `date` (`YYYY-MM-DD`), `tmax` and `tmin` with `_p10` / `_p90`, `precip` and `precip_p90`
(mm), `rain_chance`, `frost_chance`, `snow_chance`, `storm_chance`, `thunder_chance` and `slippery_chance` (% of the
members), `snow` (cm), `gust` and `gust_p90` (km/h), `sun` with `sun_p10` / `sun_p90` (hours), `weather_code` (WMO)
and `spread` (°C, 10–90 % range of the maximum temperature). With the Dunkelflaute option there are also `df_chance`
(%), `wind100` (km/h) and `sun_share` (% of a clear day).

`series` has the keys `temperature`, `precipitation` and `gusts`. Each holds `start` (Unix time of the first block),
`step_h` (hours per block) and the lists `p05`, `p25`, `p50`, `p75` and `p95` (one value per block, `null` where too
few members have data).

The integration keeps `days` and `series` out of the recorder, so these large attributes do not fill your database.

## Look and theming

The card follows the shared [card style](STYLE.md) of the cards of the-cyberspace: a standard Home Assistant card
with only theme variables, so it works in every theme, light and dark. It has a header row with an icon, the same
spacing and the same loading, error and empty states as the other cards, and one muted accent colour
(`#7A5C80` in light mode, `#C2A7C7` in dark mode). Change the accent in your theme:

```yaml
my-theme:
  ensemble-plume-accent-color: "#2E7D32"
```

The variables of version 0.2 (`--ensemble-plume-temperature-color`, `--ensemble-plume-precipitation-color`,
`--ensemble-plume-gusts-color`, `--ensemble-plume-dunkelflaute-color`) still work and override the accent for one view.

## Languages

The card, its visual editor and its error messages are available in English, Dutch (Nederlands), German (Deutsch)
and French (Français). The card follows the language of your Home Assistant profile; set `language` to choose one
yourself. Other languages fall back to English. Dates come from your browser in the same language.

### Contributing a translation

**Translation requests and improvements are welcome.** Open an issue to ask for a language, or a pull request to add
one:

1. All texts are in the `I18N` object at the top of `src/ensemble-plume-card.js`. Copy the `en` block, give it the
   two-letter language code and translate the texts. Keep the keys and the `{n}`, `{t}` … placeholders unchanged.
2. Add the language to `LANGUAGES` in `scripts/check_i18n.py` and to the `language` options in `getConfigForm`.
3. Run `python3 scripts/build.py`. It runs `scripts/check_i18n.py`, which fails on missing or extra keys and on
   changed placeholders.
4. Open a pull request. Please follow the wording Home Assistant uses in your language.

## Development

The [live demo](https://the-cyberspace.github.io/ensemble-plume-card/) runs the card outside Home Assistant, with a
small fake `hass` object. Its sensor holds synthetic sample data (a seeded random 51-member ensemble, not a
forecast) that goes through the statistics code of the integration when the site is built. It is built from `demo/`
and `dist/ensemble-plume-card.js` by `scripts/build_demo.py` and published on GitHub Pages by the `Live demo`
workflow when the card or the demo changes on `main`, and weekly. The demo makes no requests to Open-Meteo.

To run it locally: `python3 scripts/build_demo.py --integration <checkout of ha-ensemble-plume> --mdi <path to mdi.js
from the @mdi/js npm package>`, then `python3 -m http.server -d _site`. Optional query parameters:
`?lang=nl&theme=dark`.

The source is `src/ensemble-plume-card.js`. Run `python3 scripts/build.py` to copy it to `dist/` and check the
version, the data credits, the translations and that the card makes no requests. Releases are built by GitHub
Actions from a `vX.Y.Z` tag and include `ensemble-plume-card.js` as a release asset.

## Support this project

⭐ If this project is useful to you, please give it a star on GitHub. It helps other Home Assistant users find it,
and it keeps me motivated to keep improving it. Bug reports, ideas and pull requests are just as
welcome: open an issue or a discussion.

## Contributing

Bug reports, ideas, translations and pull requests are welcome. Please read the short
[contributing guide](https://github.com/the-cyberspace/.github/blob/main/CONTRIBUTING.md) first.

New ideas and extensions are always welcome. Open a
[feature request](https://github.com/the-cyberspace/ensemble-plume-card/issues/new?template=feature_request.yml) and describe what you would like to see.

This project builds on other open source projects and open data. You can find them in
[Why open source](https://the-cyberspace.github.io/open-koppelingen/en/open-source/).

## Licence

MIT, see [LICENSE](LICENSE). The weather data shown by the card keeps its own licence, see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
