De Bilt, the main weather station in the Netherlands, now gets about five days a year of 30°C (86°F) or more. From 1961 to 1990 it got two. This dataset gives the temperature there for every day since 1901, with yearly counts of hot days, frosts and heatwaves.

Updated monthly. The latest day is 21 December 2026.

## What stands out

- **Every year since 1994 has had a day of 30°C or more.** From 1951 to 1993, 17 of the 43 years had none.
- **2026 had 13 of these days,** level with 1947 and 2006. Only 1976 had more, with 14.
- **Days that stay below freezing are getting rare.** There were none in 2014, 2020, 2023 or 2024. In the 113 years before that, it happened six times.
- **2024 had 23 days with frost, the fewest since 1901.** The average from 1961 to 1990 was 65.
- **The seven warmest years are all since 2014.** 2024 and 2023 averaged 11.8°C, against 9.4°C from 1961 to 1990.
- **The hottest day was 25 July 2019,** at 37.5°C. The coldest was 27 January 1942, at -24.8°C.

## Data

- `data/yearly.csv`: one row per year, with the average temperature, hot days, frosts, heatwaves, and the highest and lowest temperature with their dates. Start here.
- `data/daily.csv`: one row per day, with the mean, lowest and highest temperature.

Temperatures are in °C. A heatwave is KNMI's: at least five days in a row at 25°C or more, three of them at 30°C or more. Both limits include the exact figure, so 30.0°C counts.

## Caveats

- **Temperatures before September 1951 are corrected, not as read.** The station changed its thermometer screen in 1950 and moved 300 metres to a more open spot in August 1951. The Dutch weather institute, KNMI, adjusted the older readings to match. Later ones are as measured.
- **That correction matters most for the hottest days, and it has changed.** KNMI counts 48 heatwaves from 1901 to 2025 in the original readings, 32 in its first correction (2016) and 39 in the second (2026), used here. [Its report](https://cdn.knmi.nl/system/data_center_publications/files/000/072/465/original/WR26-01.pdf) says long-term trends in heatwaves are highly uncertain. To avoid the question, compare years from 1952 on. The averages for 1961 to 1990 aren't affected.
- **Hot days vary a lot from year to year.** 2020 had 12 and 2021 had one. Compare averages of many years.
- **It is one place.** De Bilt is inland, near Utrecht. The coast is cooler in summer and the south-east is hotter.
- **2026 isn't complete,** so it has no yearly average yet. KNMI can still correct recent days.

## Source and licence

Source: Royal Netherlands Meteorological Institute (KNMI), [daily data for station 260, De Bilt](https://www.knmi.nl/nederland-nu/klimatologie/daggegevens), retrieved 23 December 2026. KNMI explains the corrections [here](https://www.knmi.nl/over-het-knmi/nieuws/verbeterde-homogene-temperatuurreeksen/) (in Dutch) and offers the original readings on its data platform.

Licence: [CC0](https://creativecommons.org/publicdomain/zero/1.0/). [KNMI's copyright page](https://www.knmi.nl/copyright) applies it to everything on its site unless a page says otherwise. We worked out the yearly figures and heatwaves, and our count of heatwaves matches KNMI's.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/netherlands-daily-temperature/blob/main/.github/workflows/update.yml) downloads the full record on the 2nd of each month. The build stops if a day is missing or the number of heatwaves up to 2025 changes, which would mean a new correction. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
