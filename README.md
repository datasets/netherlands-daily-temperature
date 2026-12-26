De Bilt, the station that decides when the Netherlands has a heatwave, now gets about five days a year of 30°C (86°F) or more. From 1961 to 1990 it got two. This dataset gives the temperature there for every day since 1901, with yearly counts of hot days, frosts and heatwaves.

Updated monthly, on the 2nd (see Upkeep).

## What stands out

- **Every year since 1994 has had a day of 30°C or more.** From 1951 to 1993, 17 of the 43 years had none.
- **2026 had 13 of these days,** the most since 1976, which had 14, and level with 2006.
- **Days that stay below freezing are getting rare.** There were none in 2014, 2020, 2023 or 2024. In the 113 years before that, it happened six times in the corrected record (see below).
- **2024 had 23 days with frost, the fewest since 1901.** The average from 1961 to 1990 was 65.
- **The seven warmest years are all since 2014.** 2024 and 2023 averaged 11.8°C, against 9.4°C from 1961 to 1990.
- **The hottest day was 25 July 2019,** at 37.5°C. The coldest was 27 January 1942, at -24.8°C.

## Data

- `data/yearly.csv`: one row per year, with the average temperature, hot days, frosts, heatwaves, and the highest and lowest temperature with their dates. Start here.
- `data/daily.csv`: one row per day, with the mean, lowest and highest temperature.

Temperatures are in °C. A heatwave is KNMI's: at least five days in a row at 25°C or more, three of them at 30°C or more. Both limits include the exact figure, so 30.0°C counts.

## Caveats

- **Temperatures before September 1951 are corrected, not as read.** The station changed its thermometer screen in 1950 and moved 300 metres to a more open spot in August 1951. The Dutch weather institute, KNMI, adjusted the older readings to match. Later ones are as measured, and small changes since then aren't corrected: the screen was lowered in 1961 and the station moved 220 metres in 2008.
- **That correction matters most for the hottest days, and it has changed.** From 1901 to 2025 there were 48 heatwaves in the original readings (46 in KNMI's news item), 32 in its first correction (2016) and 39 in the second (2026), used here. In 1947 there were 18 days of 30°C or more in the original readings, 8 in the first correction and 13 in this one. [KNMI's report](https://cdn.knmi.nl/system/data_center_publications/files/000/072/465/original/WR26-01.pdf) says long-term trends in heatwaves are highly uncertain. To avoid the question, compare years from 1952 on. The averages for 1961 to 1990 aren't affected.
- **The source file still carries a warning** that its daily series are "not suitable for trend analysis", because stations move and instruments change. The wording is the same for every station. KNMI has since corrected De Bilt's older temperatures for that reason.
- **Hot days vary a lot from year to year.** 2020 had 12 and 2021 had one. Compare averages of many years.
- **It is one place.** De Bilt is inland, near Utrecht. The coast is cooler in summer and the south-east is hotter.
- **The current year isn't complete,** so it has no yearly average yet. KNMI can still correct recent days.

## Source and licence

Source: Royal Netherlands Meteorological Institute (KNMI), [daily data for station 260, De Bilt](https://www.knmi.nl/nederland-nu/klimatologie/daggegevens), retrieved 23 December 2026. KNMI explains the corrections [here](https://www.knmi.nl/over-het-knmi/nieuws/verbeterde-homogene-temperatuurreeksen/) (in Dutch) and offers the original readings on its [data platform](https://dataplatform.knmi.nl/).

Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as KNMI's data platform labels the same series. [KNMI's copyright page](https://www.knmi.nl/copyright) puts what is on its site under CC0 unless a page says otherwise, so we give the stricter of the two. Credit KNMI as the source. KNMI isn't involved in this version. We worked out the yearly figures and heatwaves, and our count of heatwaves matches KNMI's.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/netherlands-daily-temperature/blob/main/.github/workflows/update.yml) downloads the full record on the 2nd of each month. The build stops if a day is missing or the temperatures before September 1951 change, which would mean a new correction. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
