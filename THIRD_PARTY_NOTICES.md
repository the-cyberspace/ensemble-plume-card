# Third-party notices

The MIT licence in [LICENSE](LICENSE) covers the code in this repository. The card bundles **no third-party
libraries** and makes **no network requests**. It draws data that the
[Ensemble plume integration](https://github.com/the-cyberspace/ha-ensemble-plume) has already fetched and summarised
in Home Assistant. That data is not part of this repository and keeps its own licence.

## Data shown by the card

| Data | Provider | Licence | Credit in the card |
|---|---|---|---|
| ECMWF IFS 0.25° ensemble (control run + 50 members), via the Ensemble API | [Open-Meteo](https://open-meteo.com/) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ([Open-Meteo licence](https://open-meteo.com/en/licence)) | "Weather data by Open-Meteo.com", linked to <https://open-meteo.com/> |
| Source model: ECMWF IFS ensemble forecasts (open data) | [European Centre for Medium-Range Weather Forecasts (ECMWF)](https://www.ecmwf.int/en/forecasts/datasets/open-data) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the ECMWF terms of use | "based on data and products of ECMWF", linked to the ECMWF open data page |

The credit line under every view of the card is required by these licences. `scripts/build.py` fails when it is
removed. Keep it visible, also in screenshots.

**ECMWF statement** (as asked by the [ECMWF licence page](https://apps.ecmwf.int/datasets/licences/general/)):
This service is based on data and products of the European Centre for Medium-Range Weather Forecasts (ECMWF).
Source: [www.ecmwf.int](https://www.ecmwf.int/). This ECMWF data is published under a Creative Commons Attribution
4.0 International (CC BY 4.0) licence. ECMWF does not accept any liability whatsoever for any error or omission in
the data, their availability, or for any loss or damage arising from their use. The data was modified: the
integration computes percentiles, daily values and the share of members that meet a threshold; the card only draws
these derived statistics.

**No endorsement.** This card is an independent project. It is not made, endorsed or supported by Open-Meteo, ECMWF
or the Home Assistant project. Their names are used only to credit the data and to describe compatibility.

## Live demo

The live demo on GitHub Pages (built from `demo/` by `scripts/build_demo.py`) shows the card with **synthetic sample
data** (seeded random numbers, not a forecast and not data from Open-Meteo or ECMWF). The sample data goes through the
statistics code of the Ensemble plume integration (MIT, same author) when the site is built. The demo makes no
requests to Open-Meteo or any other service. The demo site includes the paths of the few
[Material Design Icons](https://pictogrammers.com/library/mdi/) it uses (by Pictogrammers, Pictogrammers Free
License; the icons are under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)), taken from the
`@mdi/js` package when the site is built. They are not part of this repository or of the card.
