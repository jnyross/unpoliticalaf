# Pre-audit source drift check, 6 December 2026

**Refresh first.** All 179 retained sources were downloaded again on 6 December 2026, 17:53:35 to 18:00:43 UTC: **89 SAME, 89 CHANGED, 1 UNREACHABLE** (`imf-weo-debt`, HTTP 403, so unknown, not unchanged).
Most of the 89 changes are timestamps, page furniture or appended periods with no effect I could find. Three would alter a published figure or label: (1) Nomis has revised April 2025 pay by nation and region and added April 2026, so the regional pay figures and the sentence "the Nomis table used here has no April 2026 figures yet" are out of date; (2) Skills for Care reissued its appendix on 18 November 2026 and local authority filled posts moved from 120,000 to 120,500; (3) OECD bond yields now reach October 2026 for every G7 country (the site shows September) and France's series was revised.
Publishers also now link newer editions the site calls latest or quotes: ONS migration to June 2026 (26 November; the site says "The latest figures are for the year ending December 2025"), ONS taxes and benefits FYE 2025 (3 December) and Labour market overview November 2026 (four quoted passages are no longer at their `/latest` links), LFS table A11 November 2026, DWP Autumn Budget 2026 tables (24 November) and English Housing Survey 2025 to 2026 headline findings (26 November).
An audit of the candidate as it stands would meet these stale statements (the task brief says an earlier audit penalised a stale "provisional" label), so I recommend a targeted refresh wave and a new freeze before spending audit 18; the fresh ONS labour market files give their next release as 15 December 2026, so the window is short.
Audited source SHA C: `190fd460b8a8cd6ee8cf1c07db8f6e3924934ba8`. All 179 retained files match `data/fetched/receipts.json` (179/179).
This is an informal pre-audit by one Claude session. It is not formal audit evidence and claims no score. The site was not built, so each effect comes from reading `builder/` and comparing cells.

## What was run

- Script: `docs/standins/audits/audit-18/pre-audit/source_drift.py`, standard library only, run with `python3 -I` from the repository root at C.
- `--verify-retained` printed `179/179 retained files match receipts.json` and exited 0.
- The default mode requested each receipt's resolved `url` with User-Agent `source-drift-check`, at most one request a second to each host, a 60 second timeout and two retries. Results are in `source-drift-2026-12-06.json` (one object per source id). Downloads went to a scratch directory outside the repository and are not committed.
- `--characterise` compared each CHANGED download with the retained file, and `--check-quotes` looked for each passage quoted in `builder/explain.py` on the page now served. Their output, with the `grep` of `builder/`, is in `source-drift-2026-12-06-changes.json`.
- Every URL below was opened on 6 December 2026 by that script or its fetcher. Each source's URL, HTTP status and fetch time are in the result file; the non-SAME ones are listed at the end.

## Changes that would alter a published figure or label

### 1. Pay by nation and region (Nomis ASHE): April 2025 revised, April 2026 added

Source `nomis-ashe-places`, opened at
<https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1.data.csv?geography=2092957697,TYPE499,TYPE480&date=latestMINUS28-latest&sex=8&item=2&pay=1&measures=20100,20701&select=date_name,geography_name,geography_code,geography_type,sex_name,item_name,pay_name,measures_name,obs_value,obs_status,obs_status_name>
(HTTP 200, 2026-12-06T17:53:40Z; retained 2026-11-02T10:26:31Z).

- The retained file ends at April 2025. The fresh file has 38 more rows, all April 2026, and 21 changed cells, all April 2025.
- Median gross weekly pay, full-time employees, April 2025, retained -> fresh: London 902.7 -> 906.6; South East 815.2 -> 819.3; Northern Ireland 715.6 -> 710.9; England 769.5 -> 771.4; Wales 719.3 -> 720.4. Scotland 775.6 -> 775.4, South West 734.0 -> 737.0 and eight other areas also moved.
- `builder/data.py:1357-1367` (`earnings_places`) takes the last year in the file and marks it provisional. `builder/pages_life.py:2923` prints: "Figures by place end in April 2025 (ONS's provisional estimates): the Nomis table used here has no April 2026 figures yet." Nomis now has April 2026, and its April 2025 figures are no longer the ones retained.
- Pages: the `life/` pages built by `builder/pages_life.py`, and `uncertainty.html` (`builder/uncertainty.py:220` reads the same file for margins).
- The three sibling files (`nomis-ashe-resident`, `nomis-ashe-resident-cv`, `nomis-ashe-percentiles`) changed the same way, but the builder takes UK figures for 2025 and 2026 from the ONS Table 1 packs, which are SAME, so I found no UK figure that moves.

### 2. Adult social care filled posts (Skills for Care appendix reissued)

Source `sfc-asc-appendix-2026`, opened at
<https://www.skillsforcare.org.uk/Adult-Social-Care-Workforce-Data/workforceintelligence/resources/Our-data/ASC-Workforce-Statistical-Appendix-2026.xlsx>
(HTTP 200, 2026-12-06T17:53:36Z; `Last-Modified: Wed, 18 Nov 2026 09:37:20 GMT`; retained 2026-11-09T02:53:13Z).

- Size 1,196,112 -> 875,084 bytes. Compared cell by cell with `zipfile` and XML: 14,308 cells differ across the workbook.
- The builder reads sheet `4.7`, "Table 4.7.1. Nationality by sector" (`builder/data_nationality.py:49-55`). In that table, retained -> fresh: D30 local authority total filled posts 120000 -> 120500; C31 British, all sectors 0.67 -> 0.6748; C35 non-British, all sectors 0.33 -> 0.3252; D35 non-British, local authority 0.11 -> 0.1133; F33 non-EU, direct payment recipients 0.03 -> 0.0336.
- The shares round to the same whole per cent. The filled-posts row is printed by `builder/pages_immigration.py:39`, so `immigration.html` would show 120,500 where it now shows 120,000. C30, E30 and F30 are unchanged.

### 3. Government bond yields (OECD): a newer latest month, France revised

Source `oecd-finmark-irlt`, opened at
<https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_FINMARK,/CAN+FRA+DEU+ITA+JPN+GBR+USA.A+M.IRLT......?startPeriod=1990&format=csvfilewithlabels>
(HTTP 200, 2026-12-06T17:53:40Z; retained 2026-11-03T09:32:36Z).

- 12 new monthly rows (October 2026 for six countries, November 2026 for six) and 475 revised values: France 435 monthly and 36 annual, Canada 3, Germany 1. No UK value was revised.
- Revised cells, retained -> fresh: France 2024 annual 2.969167 -> 2.975517; France 2000 annual 5.394166 -> 5.4026; Canada 2026-08 3.675 -> 3.702222; Canada 2026-07 3.65 -> 3.547273; Germany 2026-10 3.4425 -> 3.415909.
- `builder/data_borrow.py:153` shows the latest month that all seven G7 countries have. That is September 2026 in the retained file (UK 5.24) and October 2026 in the fresh one (UK 5.34). The latest full year stays 2025, with the same values to two decimal places.
- Page: `borrowing.html` (`builder/pages_borrow.py:67-72`).

## Newer editions the publisher now links

These retained files are SAME or expected drift, but the publisher has moved on. Each line cites the page I opened on 6 December 2026.

| Source on the site | What the publisher shows now | Page opened | Site wording at risk |
|---|---|---|---|
| ONS long-term international migration, year ending December 2025 (`explain-ons-ltim-dec2025`) | "Long-term international migration, provisional: year ending June 2026", release date 26 November 2026, "This is the latest release." It gives net migration for year ending June 2025 as "updated to 204,000". The retained page now says "This is not the latest release." | <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/longterminternationalmigrationprovisional/latest> and <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/longterminternationalmigrationprovisional/yearendingdecember2025> | `builder/pages_immigration.py:107`: "The latest figures are for the year ending December 2025." `builder/pages_leaving.py:30-62` gives provisional year ending December 2025 figures. I did not compare the new release's figures for that year. |
| ONS effects of taxes and benefits, financial year ending 2024 (`explain-ons-etb-latest`) | The `/latest` address serves "financial year ending 2025", release date 3 December 2026 | <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/latest> | Three passages quoted in `builder/explain.py` (lines 216, 251, 273) are no longer on that page. The builder also reads `data/payers/raw/ons-etb-fye2024.xlsx`, which is outside the 179 and was not checked. |
| ONS Labour market overview, October 2026 (`explain-ons-lmo-latest`) | The `/latest` address serves "Labour market overview, UK: November 2026" | <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/bulletins/uklabourmarket/latest> | One passage quoted at `builder/explain.py:297` is no longer on that page; the second is still there. |
| ONS LFS sampling variability A11, October 2026 (`ons-lfs-a11`) | The dataset page links `a11nov2026.xlsx`. The retained `a11oct2026.xlsx` address still serves the same bytes. The manifest's page+find rule now resolves to the November file. | <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/labourforcesurveysamplingvariabilitya11> | `builder/uncertainty.py:653` prints the margin "for the latest period ONS publishes". `scripts/fetch_sources.py` would refuse this source until the manifest is re-pinned. |
| DWP benefit expenditure tables, Spring Forecast 2026 (`dwp-benefit-exp-sf2026`) | Page last updated 24 November 2026: "Added the Outturn and forecast tables from Autumn 2026 budget". It links `Benefit-Expenditure-and-Caseloads-Tables-Autumn-2026..xlsx` beside the Spring Forecast 2026 file. | <https://www.gov.uk/government/publications/benefit-expenditure-and-caseload-tables-2026> | `welfare.html` is built from the Spring Forecast 2026 file (`builder/data_welfare_dwp.py:1`). I did not open the autumn file or compare values. |
| English Housing Survey 2024 to 2025 (`ehs-*`, `explain-ehs-2024-25-*`) | Collection last updated 26 November 2026: "The headline findings on demographics and household resilience for the English Housing Survey 2025 to 2026 have been added" | <https://www.gov.uk/government/collections/english-housing-survey> | The retained EHS files are all SAME. I did not check how the housing pages describe their year. |
| ONS UK population estimate (`ons-ukpop`) | Series release date 26 November 2026; the CSV has a new row `2026` = 69564000 and no revised year | <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/timeseries/ukpop/pop> | No moving figure found. |

Checked and not newer:

- ASHE: the bulletin's latest release is dated 22 October 2026 and says "Estimates for 2026 are provisional", and the Table 1 dataset page lists "2026 provisional edition" first. Pages: <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/bulletins/annualsurveyofhoursandearnings/latest> and <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/allemployeesashetable1>. `ashe-2026-table1-provisional` and `ashe-2025-table1-revised` are SAME, so the UK "provisional" label for April 2026 still matches ONS.
- OBR: the home page lists "Economic and fiscal outlook – October 2026", "Last published: 28 October 2026", "Next release: Spring 2027". Page: <https://obr.uk/>. (<https://obr.uk/efo/> redirected to the March 2026 forecast page, so I relied on the home page.) On the retained forecast page the presentation slides changed size (185.39 KB -> 186.32 KB, still dated 28 October 2026): <https://obr.uk/efo/economic-and-fiscal-outlook-october-2026/>.
- NATO: the newest file linked is `def-exp-2026-en.pdf`, which is the retained edition and SAME. Page: <https://www.nato.int/cps/en/natohq/topics_49198.htm>.

Could not tell:

- NHS workforce statistics: both retained August 2026 files are SAME (`Last-Modified: Fri, 23 Oct 2026 14:02:18 GMT` on the data tables), but the series page <https://digital.nhs.uk/data-and-information/publications/statistical/nhs-workforce-statistics> returned HTTP 403 to two fetchers, so I do not know whether September 2026 is published.

## Unreachable

- `imf-weo-debt`: <https://www.imf.org/external/datamapper/api/v1/GG_DEBT_GDP/CAN/FRA/DEU/ITA/JPN/GBR/USA> returned HTTP 403 on all three attempts (last at 2026-12-06T17:53:50Z). It is read by `builder/data_borrow.py` for `borrowing.html`. Its state is unknown. The repository's own fetcher sends a different User-Agent and may get through.

## Explainer quotes

`--check-quotes` parsed `builder/explain.py` without running it and tested 95 quoted passages against the page now served. All 95 are in the retained pages. Four are missing from the fresh page, all at `/latest` addresses that now serve a newer bulletin:

| `explain.py` line | Source | Passage begins |
|---|---|---|
| 216 | `explain-ons-etb-latest` | "For retired households, 90.1% were net recipients, largely reflecting" |
| 251 | `explain-ons-etb-latest` | "Income tax thresholds in FYE 2024 remained at 2022 levels, creating fi" |
| 273 | `explain-ons-etb-latest` | "The richest fifth of people's mean equivalised household income before" |
| 297 | `explain-ons-lmo-latest` | "As part of work to address quality concerns with the LFS, response lev" |

The quotes are still accurate for the bulletins they name. A reader who follows the link lands on a different bulletin.

## What John needs to decide

1. Refresh before audit 18, or audit C knowing the items above will be found. I recommend the refresh.
2. If refreshing, how far to go. The smallest wave that removes the stale statements: the four Nomis ASHE files, the Skills for Care appendix, the OECD yields file, a re-pin of A11, and dated addresses (not `/latest`) for the two ONS bulletins. Moving to migration year ending June 2026, DWP autumn 2026 and EHS 2025 to 2026 is a larger content change.
3. Timing. The ONS series files give their next releases as 15 December 2026 (labour market) and 16 December 2026 (consumer prices), so monthly series will drift again after that.

A refresh changes `data/` and `builder/`, so it means a new candidate and a new freeze. This note changes nothing outside `docs/standins/audits/audit-18/pre-audit/`.

## Every CHANGED data file (36)

"Existing cells differ" counts cells in rows present in both files. For ONS series the two cells are the `Release date` and `Next release` rows.

| id | kind | what changed (retained -> fresh) | `grep -rn <basename> builder/` | effect on the site |
|---|---|---|---|---|
| `ons-mgrz` | csv | rows 951 -> 953; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3` and `2026 AUG` (34625); only `Release date` (20-10-2026 -> 17-11-2026) and `Next release` (17 November 2026 -> 15 December 2026) differ in existing rows. | `data.py:2663`, `data.py:965`, `data_life_extra.py:254` | None found: `work()` and `history()` read the `Q2` row of each year (data.py:961-975, 2659-2670) and data_life_extra.py:346 reads `JUN` rows. Periods appended only. |
| `ons-lf24` | csv | rows 951 -> 953; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3` and `2026 AUG` (75.4); existing rows differ only in `Release date` and `Next release`. | `data.py:2660`, `data.py:962` | None found: Q2 rows only (data.py:961-999). |
| `ons-mgsv` | csv | rows 951 -> 953; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (78.4); metadata rows only otherwise. | `data.py:2661`, `data.py:963` | None found: Q2 rows only. |
| `ons-lf25` | csv | rows 951 -> 953; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (72.5); metadata rows only otherwise. | `data.py:2662`, `data.py:964` | None found: Q2 rows only. |
| `ons-ycbe` | csv | rows 599 -> 601; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (25837); metadata rows only otherwise. | `data.py:2664`, `data.py:966` | None found: Q2 rows only. |
| `ons-l522` | csv | rows 666 -> 667; 1 new, 0 dropped, 2 existing cells differ. Added `2026 OCT` (144.6); `Release date` 21-10-2026 -> 18-11-2026, `Next release` 18 November 2026 -> 16 December 2026. | `data.py:1159`, `data.py:1355`, `data.py:1559`, `data_age_pay.py:76`, `data_generations.py:21`, `data_life_extra.py:40`, `data_life_extra.py:699`, `data_tax_comparison.py:136` | No existing index value revised. The readers I traced use April rows (`cpih.apr.<year>`); I did not trace every consumer. |
| `ons-a3wx` | csv | rows 460 -> 462; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3` (530), `2026 SEP` (529); metadata rows only otherwise. | no match | Not read by name anywhere in builder/ (no grep match for file or id). |
| `nomis-ashe-resident` | csv | rows 217 -> 226; 9 new, 0 dropped, 8 existing cells differ. All 9 new rows are April 2026; all 8 revised cells are April 2025 `OBS_VALUE`, e.g. male full-time 814.6 -> 817.0, male part-time 255.8 -> 256.4, female full-time 709.8 -> 709.7, female part-time 288.5 -> 288.0, male 740.6 -> 740.5. | `data.py:1158`, `data.py:1201` | None found on figures: `earnings()` skips years in `ASHE_TABLE1` (2025, 2026), which come from the ONS Table 1 packs (both SAME). |
| `nomis-ashe-sex-codes` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared` (the response timestamp). | no match | None: timestamp only. |
| `ons-ycbh` | csv | rows 599 -> 601; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (8787); metadata rows only otherwise. | `data.py:2665`, `data.py:967` | None found: Q2 rows only. |
| `ons-ukpop` | csv | rows 63 -> 64; 1 new, 0 dropped, 1 existing cells differ. Added row `2026` (69564000); `Release date` 01-10-2026 -> 26-11-2026. | `data.py:2154` | No existing year revised. `population()` (data.py:2151-2172) would gain a `pop.uk.2026` fact; holiday rates use the GB series from 2024, so I found no published figure that moves. Not built, so not proven. |
| `ons-gbpop` | csv | rows 63 -> 63; 0 new, 0 dropped, 1 existing cells differ. Only `Release date` 01-10-2026 -> 26-11-2026. | `data.py:2155` | None: no data row differs. |
| `nomis-ashe-places` | csv | rows 961 -> 1001; 38 new, 0 dropped, 21 existing cells differ. 38 new rows, all April 2026; 21 revised cells, all April 2025, e.g. London 902.7 -> 906.6, South East 815.2 -> 819.3, Northern Ireland 715.6 -> 710.9, England 769.5 -> 771.4, Wales 719.3 -> 720.4. | `data.py:1354`, `data.py:1377`, `uncertainty.py:220`, `uncertainty.py:236` | **Alters published figures and a label.** `earnings_places()` takes the file's last year and marks it provisional (data.py:1357-1367). The retained file ends at April 2025, so `life/` pages and `uncertainty.html` show April 2025 pay by nation and region with values Nomis has since revised, and pages_life.py:2923 prints that the Nomis table 'has no April 2026 figures yet', which is no longer true. |
| `ons-ybud` | csv | rows 591 -> 593; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (60.2); metadata rows only otherwise. | no match (source id named in `pages_generations.py`, `pages_history.py`, `pages_life.py`, `sources.py`) | No existing value revised; periods appended only. |
| `ons-ybug` | csv | rows 591 -> 593; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (84.6); metadata rows only otherwise. | no match (source id named in `pages_age_pay.py`, `pages_generations.py`, `pages_history.py`, `pages_life.py`, `sources.py`) | No existing value revised; periods appended only. |
| `ons-ybuj` | csv | rows 591 -> 593; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (85.4); metadata rows only otherwise. | no match (source id named in `pages_generations.py`, `pages_history.py`, `pages_life.py`, `sources.py`) | No existing value revised; periods appended only. |
| `ons-lf2u` | csv | rows 591 -> 593; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (72.6); metadata rows only otherwise. | no match (source id named in `pages_history.py`, `pages_life.py`, `sources.py`) | No existing value revised; periods appended only. |
| `ons-lfk6` | csv | rows 591 -> 593; 2 new, 0 dropped, 2 existing cells differ. Added `2026 Q3`, `2026 AUG` (13.1); metadata rows only otherwise. | no match (source id named in `pages_history.py`, `pages_life.py`, `sources.py`) | No existing value revised; periods appended only. |
| `nomis-aps-measure-codes` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match (source id named in `sources.py`) | None: timestamp only. |
| `nomis-ashe-resident-cv` | csv | rows 433 -> 451; 18 new, 0 dropped, 8 existing cells differ. 18 new rows, all April 2026; 8 revised cells, all April 2025 values (same five as above). | `uncertainty.py:166`, `uncertainty.py:193` | None found on figures: `uncertainty.ashe()` skips 2025 and 2026 for UK groups (uncertainty.py:172). |
| `nomis-ashe-measure-codes` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match (source id named in `sources.py`) | None: timestamp only. |
| `nomis-ashe-def` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match | None: timestamp only. |
| `nomis-aps-def` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match | None: timestamp only. |
| `wales-dwelling-stock-meta` | json | 18 values differ, 55 fields gone, 0 new. Response restructured: dimension order `YearCode, TenureCode, AreaCode` -> `AreaCode, YearCode, TenureCode`, 16,672 -> 14,819 bytes. | no match | None found: not read by builder/, and the data file `wales-dwelling-stock` is SAME. |
| `nomis-ashe-item-codes` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match (source id named in `sources.py`) | None: timestamp only. |
| `nomis-ashe-percentiles` | csv | rows 1441 -> 1501; 60 new, 0 dropped, 34 existing cells differ. 60 new rows, all April 2026; 34 revised cells, all April 2025, e.g. median 642.5 -> 641.7, median annual change 4.7 -> 4.6, mean 757.5 -> 761.1, mean annual change 5.7 -> 6.2. | `data_life_extra.py:25` | None found on figures: `pay_spread()` skips years in `ASHE_TABLE1` (data_life_extra.py:88). Its code comment 'the Nomis file stops at the provisional April 2025' is now out of date. |
| `nomis-wfj-search` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match | None: timestamp only. |
| `nomis-wfj-def` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match | None: timestamp only. |
| `nomis-wfj-industry-codes` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match | None: timestamp only. |
| `nomis-wfj-industry-types` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match | None: timestamp only. |
| `nomis-wfj-industry-children` | json | 1 values differ, 0 fields gone, 0 new. Only `/structure/header/prepared`. | no match | None: timestamp only. |
| `oecd-gov-cofog` | csv | rows 4021 -> 4021; 0 new, 0 dropped, 20 existing cells differ. Same 4,020 observations; all 20 revised cells are Colombia 2023 and 2024, e.g. education 2024 3.428 -> 3.875, social protection 2024 8.909 -> 10.362. | `data_intl.py:27` | None found: `data_intl` keeps the UK, the OECD average row and G7 defence (data_intl.py:173-177). No UK, G7 or OECD-average cell differs. |
| `oecd-finmark-irlt` | csv | rows 3325 -> 3337; 12 new, 0 dropped, 475 existing cells differ. 12 new monthly rows (2026-10 for CAN, FRA, ITA, JPN, GBR, USA; 2026-11 for all but ITA); 475 revised `OBS_VALUE` cells: France 435 monthly and 36 annual (e.g. 2024 annual 2.969167 -> 2.975517), Canada 3 months (2026-08 3.675 -> 3.702222), Germany 1 (2026-10 3.4425 -> 3.415909). No UK cell revised. | `data_borrow.py:28` | **Alters published figures on `borrowing.html`.** `data_borrow` shows the latest month every G7 country has (data_borrow.py:153): September 2026 in the retained file, October 2026 now (UK 5.24 -> 5.34). The latest full year stays 2025 with the same values to two decimals, but France's earlier annual yields move in the third decimal. |
| `sfc-asc-appendix-2026` | xlsx | 1,196,112 -> 875,084 bytes; Last-Modified Wed, 18 Nov 2026 09:37:20 GMT; 14,308 cells differ, 1,867 new, 1,551 gone, across 38 sheets. Reissued by the publisher. | `data_nationality.py:50` | **Alters a published figure on `immigration.html`.** `data_nationality` reads sheet `4.7`, Table 4.7.1. Cell D30 (local authority filled posts) is 120000 -> 120500; the share cells are now unrounded (all sectors non-British C35 0.33 -> 0.3252, British C31 0.67 -> 0.6748), which round to the same whole per cent. pages_immigration.py:39 prints the filled-posts row. |
| `boe-mortgage-rates` | csv | rows 130 -> 131; 1 new, 0 dropped, 0 existing cells differ. Added `31 Oct 2026,4.7,4.38,4.78,4.82,4.73`; no existing row differs. | `data_buyers.py:41` | A refresh adds October 2026 to the monthly series read by `_new_mortgage_rates()` (data_buyers.py:290-312); any latest-month figure built from it would move one month. No existing value revised. |
| `boe-effective-rates-notes` | xml | `<Cube  FIRST_OBS='2016-01-31' LAST_OBS='2026-09-30'/>` -> `<Cube  FIRST_OBS='2016-01-31' LAST_OBS='2026-10-31'/>`.  | no match (source id named in `pages_life_extra.py`, `sources.py`) | Only the series' last-observation date moved; the notes text is unchanged. |

## Every CHANGED HTML page (53)

Byte drift is expected on these. 52 of 53 have the same set of data-file links (`/file?uri=`, `assets.publishing.service.gov.uk`, `files.digital.nhs.uk`); 18 have different visible text.

| id | data-file links (retained / fresh) | link set changed | visible text changed | note |
|---|---|---|---|---|
| `ehs-tenure-page` | 15 / 15 | no | yes | GOV.UK template now shows '9 July 2026 — See all updates'; same 15 data links. |
| `ott-uk-residents-page` | 20 / 20 | no | no |  |
| `dfe-spc-page` | 1 / 1 | no | yes | Page template now renders far more text (307 -> 1,259 fragments); still 'Academic year 2025/26'; same single data link. |
| `gov-income-tax-rates` | 0 / 0 | no | no |  |
| `gov-income-tax-rates-previous` | 0 / 0 | no | no |  |
| `gov-ni-rates` | 0 / 0 | no | no |  |
| `gov-self-employed-ni` | 0 / 0 | no | no |  |
| `dfe-spc-2015-page` | 8 / 8 | no | yes | GOV.UK template now shows '16 July 2015 — See all updates'; same 8 data links. |
| `ons-lfs-a11-page` | 1 / 1 | YES | yes | **New edition.** Link `a11oct2026.xlsx` replaced by `a11nov2026.xlsx`; page text '20 October 2026' -> '15 December 2026', 'xlsx (31.8 KB)' -> 'xlsx (32.2 KB)'. |
| `ons-uncertainty-guide` | 2 / 2 | no | no |  |
| `explain-ons-psf-2021-03` | 0 / 0 | no | no |  |
| `explain-ons-2008-recession` | 0 / 0 | no | yes | Side panel 'Released on 20 October 2026' -> 'Released on 17 November 2026' only. |
| `explain-ons-ashe-2022` | 0 / 0 | no | no |  |
| `explain-ons-lmo-latest` | 0 / 0 | no | yes | The `/latest` address now serves 'Labour market overview, UK: November 2026' (retained: October 2026). One quoted passage is gone (see quotes). |
| `explain-ons-travel-2024` | 0 / 0 | no | no |  |
| `explain-hmrc-itl-commentary` | 6 / 6 | no | no |  |
| `explain-ons-etb-latest` | 0 / 0 | no | yes | The `/latest` address now serves 'financial year ending 2025' (retained: financial year ending 2024). Three quoted passages are gone (see quotes). |
| `explain-ons-etb-fye2016` | 7 / 7 | no | no |  |
| `explain-ons-psf-2023-03` | 0 / 0 | no | no |  |
| `explain-ons-travel-2021` | 0 / 0 | no | no |  |
| `explain-ons-travel-2022` | 0 / 0 | no | no |  |
| `explain-ehs-2023-24-rented-report` | 32 / 32 | no | no |  |
| `explain-ehs-2024-25-ch1` | 11 / 11 | no | no |  |
| `explain-ehs-2024-25-ch2` | 6 / 6 | no | no |  |
| `explain-hmrc-spi-2324-commentary` | 15 / 15 | no | no |  |
| `explain-hmrc-spi-quality` | 2 / 2 | no | no |  |
| `ni-de-enrolments-2025-26` | 0 / 0 | no | no |  |
| `etb-hist-page` | 10 / 10 | no | no |  |
| `ons-affordability-page` | 1 / 1 | no | no |  |
| `ons-jobs02-page` | 1 / 1 | no | no |  |
| `explain-ons-lfs-qmi` | 0 / 0 | no | no |  |
| `ons-families-households-page` | 1 / 1 | no | no |  |
| `explain-dmo-about-gilts` | 0 / 0 | no | no |  |
| `explain-obr-debt-interest` | 0 / 0 | no | yes | Menu item 'Economic and fiscal outlook – October 2026' -> 'Latest FER' only. |
| `explain-obr-additional-rate-2012` | 0 / 0 | no | yes | Menu item rename only ('Latest FER'). |
| `explain-obr-additional-rate-2014` | 0 / 0 | no | yes | Menu item rename only ('Latest FER'). |
| `explain-obr-frs-2025` | 0 / 0 | no | yes | Menu item rename only ('Latest FER'). |
| `explain-obr-efo-oct-2026` | 0 / 0 | no | yes | Presentation slides file size 185.39 KB -> 186.32 KB (same date, 28 October 2026); menu item renamed to 'Latest FER'. |
| `explain-mac-annual-2025` | 41 / 41 | no | no |  |
| `explain-obr-migration-fiscal` | 0 / 0 | no | yes | Menu item rename only ('Latest FER'). |
| `explain-obr-migration-gdp` | 0 / 0 | no | yes | Menu item rename only ('Latest FER'). |
| `explain-ons-ltim-dec2025` | 0 / 0 | no | yes | Banner changed from 'This is the latest release.' to 'This is not the latest release.' |
| `explain-ons-ltim-yearending-dec-2025` | 0 / 0 | no | yes | Same page as above: 'This is not the latest release.' |
| `explain-ons-uk-emigration-explained` | 0 / 0 | no | yes | Related-links block now points at 'year ending June 2026', 'Released on 26 November 2026'. Article text otherwise the same. |
| `explain-hmrc-nondom-2025` | 8 / 8 | no | no |  |
| `sfc-terms` | 0 / 0 | no | yes | Site menu items changed; terms text not otherwise different in the fragments compared. |
| `ons-mye-uk-mid2025` | 0 / 0 | no | no |  |
| `parl-hansard-1998-tuition-fees` | 0 / 0 | no | no |  |
| `data-gov-life-tables-historic` | 0 / 0 | no | no |  |
| `ons-life-tables-2024-related` | 0 / 0 | no | no |  |
| `ons-ashe-age-single-year-adhoc` | 1 / 1 | no | no |  |
| `hansard-ni-1992` | 0 / 0 | no | no |  |
| `gov-employer-rates-2025` | 0 / 0 | no | no |  |

## URL opened for every source that is not SAME (90)

The 89 SAME sources, with their URLs, hashes and fetch times, are in `source-drift-2026-12-06.json`.

| id | classification | HTTP | fetched (UTC) | URL opened |
|---|---|---|---|---|
| `ons-mgrz` | CHANGED | 200 | 2026-12-06T17:53:35Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/mgrz/lms> |
| `ons-lf24` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/lf24/lms> |
| `ons-mgsv` | CHANGED | 200 | 2026-12-06T17:53:37Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/mgsv/lms> |
| `ons-lf25` | CHANGED | 200 | 2026-12-06T17:53:38Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/lf25/lms> |
| `ons-ycbe` | CHANGED | 200 | 2026-12-06T17:53:39Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/ycbe/lms> |
| `ons-l522` | CHANGED | 200 | 2026-12-06T17:54:10Z | <https://www.ons.gov.uk/generator?format=csv&uri=/economy/inflationandpriceindices/timeseries/l522/mm23> |
| `ons-a3wx` | CHANGED | 200 | 2026-12-06T17:54:11Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/earningsandworkinghours/timeseries/a3wx/lms> |
| `nomis-ashe-resident` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1.data.csv?geography=2092957697&date=latestMINUS28-latest&sex=1,2,3,4,5,6,7,8,9&item=2&pay=1&measures=20100&select=date_name,geography_name,sex,sex_name,item_name,pay_name,measures_name,obs_value,obs_status,obs_status_name> |
| `nomis-ashe-sex-codes` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1/sex.def.sdmx.json> |
| `ehs-tenure-page` | CHANGED | 200 | 2026-12-06T17:53:35Z | <https://www.gov.uk/government/statistical-data-sets/tenure-trends-and-cross-tenure-analysis> |
| `ott-uk-residents-page` | CHANGED | 200 | 2026-12-06T17:54:48Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/leisureandtourism/datasets/ukresidentsvisitsabroad> |
| `dfe-spc-page` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics> |
| `ons-ycbh` | CHANGED | 200 | 2026-12-06T17:54:49Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/ycbh/lms> |
| `gov-income-tax-rates` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://www.gov.uk/income-tax-rates> |
| `gov-income-tax-rates-previous` | CHANGED | 200 | 2026-12-06T17:53:37Z | <https://www.gov.uk/income-tax-rates/previous-tax-years> |
| `gov-ni-rates` | CHANGED | 200 | 2026-12-06T17:53:38Z | <https://www.gov.uk/national-insurance-rates-letters> |
| `gov-self-employed-ni` | CHANGED | 200 | 2026-12-06T17:53:40Z | <https://www.gov.uk/self-employed-national-insurance-rates> |
| `dfe-spc-2015-page` | CHANGED | 200 | 2026-12-06T17:53:41Z | <https://www.gov.uk/government/statistics/schools-pupils-and-their-characteristics-january-2015> |
| `ons-ukpop` | CHANGED | 200 | 2026-12-06T17:55:23Z | <https://www.ons.gov.uk/generator?format=csv&uri=/peoplepopulationandcommunity/populationandmigration/populationestimates/timeseries/ukpop/pop> |
| `ons-gbpop` | CHANGED | 200 | 2026-12-06T17:55:55Z | <https://www.ons.gov.uk/generator?format=csv&uri=/peoplepopulationandcommunity/populationandmigration/populationestimates/timeseries/gbpop/pop> |
| `nomis-ashe-places` | CHANGED | 200 | 2026-12-06T17:53:40Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1.data.csv?geography=2092957697,TYPE499,TYPE480&date=latestMINUS28-latest&sex=8&item=2&pay=1&measures=20100,20701&select=date_name,geography_name,geography_code,geography_type,sex_name,item_name,pay_name,measures_name,obs_value,obs_status,obs_status_name> |
| `ons-ybud` | CHANGED | 200 | 2026-12-06T17:55:56Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/ybud/lms> |
| `ons-ybug` | CHANGED | 200 | 2026-12-06T17:55:57Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/ybug/lms> |
| `ons-ybuj` | CHANGED | 200 | 2026-12-06T17:55:58Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/ybuj/lms> |
| `ons-lf2u` | CHANGED | 200 | 2026-12-06T17:55:59Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/lf2u/lms> |
| `ons-lfk6` | CHANGED | 200 | 2026-12-06T17:56:30Z | <https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/lfk6/lms> |
| `nomis-aps-measure-codes` | CHANGED | 200 | 2026-12-06T17:53:41Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_17_5/measures.def.sdmx.json> |
| `nomis-ashe-resident-cv` | CHANGED | 200 | 2026-12-06T17:53:42Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1.data.csv?geography=2092957697&date=latestMINUS28-latest&sex=1,2,3,4,5,6,7,8,9&item=2&pay=1&measures=20100,20701&select=date_name,geography_name,sex,sex_name,item_name,pay_name,measures_name,obs_value,obs_status,obs_status_name> |
| `nomis-ashe-measure-codes` | CHANGED | 200 | 2026-12-06T17:53:43Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1/measures.def.sdmx.json> |
| `ons-lfs-a11-page` | CHANGED | 200 | 2026-12-06T17:56:33Z | <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/labourforcesurveysamplingvariabilitya11> |
| `nomis-ashe-def` | CHANGED | 200 | 2026-12-06T17:53:45Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1.def.sdmx.json> |
| `nomis-aps-def` | CHANGED | 200 | 2026-12-06T17:53:46Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_17_5.def.sdmx.json> |
| `ons-uncertainty-guide` | CHANGED | 200 | 2026-12-06T17:56:35Z | <https://www.ons.gov.uk/methodology/methodologytopicsandstatisticalconcepts/uncertaintyandhowwemeasureit> |
| `explain-ons-psf-2021-03` | CHANGED | 200 | 2026-12-06T17:56:37Z | <https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/bulletins/publicsectorfinances/march2021> |
| `explain-ons-2008-recession` | CHANGED | 200 | 2026-12-06T17:56:37Z | <https://www.ons.gov.uk/economy/grossdomesticproductgdp/articles/the2008recession10yearson/2018-04-30> |
| `explain-ons-ashe-2022` | CHANGED | 200 | 2026-12-06T17:57:09Z | <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/bulletins/annualsurveyofhoursandearnings/2022> |
| `explain-ons-lmo-latest` | CHANGED | 200 | 2026-12-06T17:57:10Z | <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/bulletins/uklabourmarket/latest> |
| `explain-ons-travel-2024` | CHANGED | 200 | 2026-12-06T17:57:11Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/leisureandtourism/articles/traveltrends/2024> |
| `explain-hmrc-itl-commentary` | CHANGED | 200 | 2026-12-06T17:53:42Z | <https://www.gov.uk/government/statistics/income-tax-liabilities-statistics-tax-year-2023-to-2024-to-tax-year-2026-to-2027/bulletin-commentary> |
| `explain-ons-etb-latest` | CHANGED | 200 | 2026-12-06T17:57:12Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/latest> |
| `explain-ons-etb-fye2016` | CHANGED | 200 | 2026-12-06T17:57:13Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/financialyearending2016> |
| `explain-ons-psf-2023-03` | CHANGED | 200 | 2026-12-06T17:57:15Z | <https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/bulletins/publicsectorfinances/march2023> |
| `explain-ons-travel-2021` | CHANGED | 200 | 2026-12-06T17:57:15Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/leisureandtourism/articles/traveltrends/2021> |
| `explain-ons-travel-2022` | CHANGED | 200 | 2026-12-06T17:57:16Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/leisureandtourism/articles/traveltrends/2022> |
| `explain-ehs-2023-24-rented-report` | CHANGED | 200 | 2026-12-06T17:53:43Z | <https://www.gov.uk/government/statistics/english-housing-survey-2023-to-2024-rented-sectors/english-housing-survey-2023-24-rented-sectors> |
| `explain-ehs-2024-25-ch1` | CHANGED | 200 | 2026-12-06T17:53:44Z | <https://www.gov.uk/government/statistics/chapters-for-english-housing-survey-2024-to-2025-headline-findings-on-demographics-and-household-resilience/chapter-1-profile-of-households-and-dwellings> |
| `explain-ehs-2024-25-ch2` | CHANGED | 200 | 2026-12-06T17:53:45Z | <https://www.gov.uk/government/statistics/chapters-for-english-housing-survey-2024-to-2025-headline-findings-on-demographics-and-household-resilience/chapter-2-housing-costs-and-affordability> |
| `explain-hmrc-spi-2324-commentary` | CHANGED | 200 | 2026-12-06T17:53:46Z | <https://www.gov.uk/government/statistics/personal-incomes-statistics-for-the-tax-year-2023-to-2024/personal-incomes-statistics-2023-to-2024-commentary> |
| `explain-hmrc-spi-quality` | CHANGED | 200 | 2026-12-06T17:53:47Z | <https://www.gov.uk/government/statistics/personal-incomes-statistics-for-the-tax-year-2023-to-2024/background-quality-report-personal-income-statistics-release> |
| `ni-de-enrolments-2025-26` | CHANGED | 200 | 2026-12-06T17:53:35Z | <https://www.education-ni.gov.uk/publications/school-enrolments-202526-statistical-bulletins> |
| `wales-dwelling-stock-meta` | CHANGED | 200 | 2026-12-06T17:53:35Z | <https://api.stats.gov.wales/v1/6476cc20-ddeb-46a5-be64-10a23c8a159f> |
| `etb-hist-page` | CHANGED | 200 | 2026-12-06T17:58:14Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/theeffectsoftaxesandbenefitsonhouseholdincomehistoricaldatasets> |
| `nomis-ashe-item-codes` | CHANGED | 200 | 2026-12-06T17:53:47Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1/item.def.sdmx.json> |
| `nomis-ashe-percentiles` | CHANGED | 200 | 2026-12-06T17:53:48Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_30_1.data.csv?geography=2092957697&date=latestMINUS28-latest&sex=7,8&pay=1&measures=20100,20701&select=date_name,geography_name,sex,sex_name,item,item_name,pay_name,measures,measures_name,obs_value,obs_status,obs_status_name> |
| `nomis-wfj-search` | CHANGED | 200 | 2026-12-06T17:53:51Z | <https://www.nomisweb.co.uk/api/v01/dataset/def.sdmx.json?search=*workforce*> |
| `nomis-wfj-def` | CHANGED | 200 | 2026-12-06T17:53:52Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_130_1.def.sdmx.json> |
| `ons-affordability-page` | CHANGED | 200 | 2026-12-06T17:58:47Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/housing/datasets/ratioofhousepricetoworkplacebasedearningslowerquartileandmedian> |
| `ons-jobs02-page` | CHANGED | 200 | 2026-12-06T17:58:48Z | <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/datasets/workforcejobsbyindustryjobs02> |
| `nomis-wfj-industry-codes` | CHANGED | 200 | 2026-12-06T17:53:56Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_130_1/industry.def.sdmx.json?search=*> |
| `nomis-wfj-industry-types` | CHANGED | 200 | 2026-12-06T17:53:57Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_130_1/industry/types.def.sdmx.json> |
| `nomis-wfj-industry-children` | CHANGED | 200 | 2026-12-06T17:53:58Z | <https://www.nomisweb.co.uk/api/v01/dataset/NM_130_1/industry/37748736.def.sdmx.json> |
| `explain-ons-lfs-qmi` | CHANGED | 200 | 2026-12-06T17:58:52Z | <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/methodologies/labourforcesurveylfsqmi> |
| `ons-families-households-page` | CHANGED | 200 | 2026-12-06T17:59:25Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/families/datasets/familiesandhouseholdsfamiliesandhouseholds> |
| `oecd-gov-cofog` | CHANGED | 200 | 2026-12-06T17:53:39Z | <https://sdmx.oecd.org/public/rest/data/OECD.GOV.GIP,DSD_GOV_COFOG@DF_GOV_COFOG_YU,/A..GE.PT_B1GQ.S13.GF01+GF02+GF03+GF04+GF05+GF06+GF07+GF08+GF09+GF10..?startPeriod=2015&format=csvfilewithlabels> |
| `oecd-finmark-irlt` | CHANGED | 200 | 2026-12-06T17:53:40Z | <https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_FINMARK,/CAN+FRA+DEU+ITA+JPN+GBR+USA.A+M.IRLT......?startPeriod=1990&format=csvfilewithlabels> |
| `imf-weo-debt` | UNREACHABLE | 403 | 2026-12-06T17:53:50Z | <https://www.imf.org/external/datamapper/api/v1/GG_DEBT_GDP/CAN/FRA/DEU/ITA/JPN/GBR/USA> |
| `explain-dmo-about-gilts` | CHANGED | 200 | 2026-12-06T17:53:35Z | <https://www.dmo.gov.uk/responsibilities/gilt-market/about-gilts/> |
| `explain-obr-debt-interest` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://obr.uk/forecasts-in-depth/tax-by-tax-spend-by-spend/debt-interest-central-government-net/> |
| `explain-obr-additional-rate-2012` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://obr.uk/box/the-additional-rate-of-income-tax/> |
| `explain-obr-additional-rate-2014` | CHANGED | 200 | 2026-12-06T17:53:37Z | <https://obr.uk/box/effect-of-the-additional-rate-of-income-tax-on-receipts/> |
| `explain-obr-frs-2025` | CHANGED | 200 | 2026-12-06T17:53:39Z | <https://obr.uk/frs/fiscal-risks-and-sustainability-july-2025/> |
| `explain-obr-efo-oct-2026` | CHANGED | 200 | 2026-12-06T17:53:39Z | <https://obr.uk/efo/economic-and-fiscal-outlook-october-2026/> |
| `explain-mac-annual-2025` | CHANGED | 200 | 2026-12-06T17:53:48Z | <https://www.gov.uk/government/publications/migration-advisory-committee-annual-report-2025/migration-advisory-committee-mac-annual-report-2025-accessible> |
| `explain-obr-migration-fiscal` | CHANGED | 200 | 2026-12-06T17:53:40Z | <https://obr.uk/box/the-impact-of-migration-on-the-fiscal-forecast/> |
| `explain-obr-migration-gdp` | CHANGED | 200 | 2026-12-06T17:53:42Z | <https://obr.uk/box/net-migration-and-gdp-per-person/> |
| `explain-ons-ltim-dec2025` | CHANGED | 200 | 2026-12-06T17:59:27Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/longterminternationalmigrationprovisional/yearendingdecember2025> |
| `explain-ons-ltim-yearending-dec-2025` | CHANGED | 200 | 2026-12-06T17:59:27Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/longterminternationalmigrationprovisional/yearendingdecember2025> |
| `explain-ons-uk-emigration-explained` | CHANGED | 200 | 2026-12-06T17:59:28Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/articles/ukemigrationexplainedwhatweknowaboutbritsmovingabroad/2026-05-21> |
| `explain-hmrc-nondom-2025` | CHANGED | 200 | 2026-12-06T17:53:49Z | <https://www.gov.uk/government/statistics/statistics-on-non-domiciled-taxpayers-in-the-uk/statistical-commentary-on-non-domiciled-taxpayers-in-the-uk> |
| `sfc-asc-appendix-2026` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://www.skillsforcare.org.uk/Adult-Social-Care-Workforce-Data/workforceintelligence/resources/Our-data/ASC-Workforce-Statistical-Appendix-2026.xlsx> |
| `sfc-terms` | CHANGED | 200 | 2026-12-06T17:53:39Z | <https://www.skillsforcare.org.uk/Privacy-and-legal/Terms-and-conditions.aspx> |
| `ons-mye-uk-mid2025` | CHANGED | 200 | 2026-12-06T17:59:30Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/bulletins/annualmidyearpopulationestimates/mid2025> |
| `boe-mortgage-rates` | CHANGED | 200 | 2026-12-06T17:53:35Z | <https://www.bankofengland.co.uk/boeapps/iadb/fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/2008&Dateto=now&SeriesCodes=CFMZ6JM,CFMZ6JO,CFMZ6JV,CFMZ6JX,CFMZ6K3&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N> |
| `parl-hansard-1998-tuition-fees` | CHANGED | 200 | 2026-12-06T17:53:35Z | <https://api.parliament.uk/historic-hansard/written-answers/1998/dec/07/tuition-fees> |
| `data-gov-life-tables-historic` | CHANGED | 200 | 2026-12-06T17:53:35Z | <https://www.data.gov.uk/dataset/historic_and_projected_data_from_the_period_and_cohort_life_tables> |
| `ons-life-tables-2024-related` | CHANGED | 200 | 2026-12-06T17:59:31Z | <https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/lifeexpectancies/bulletins/pastandprojecteddatafromtheperiodandcohortlifetables/2024baseduk1981to2074/relateddata> |
| `ons-ashe-age-single-year-adhoc` | CHANGED | 200 | 2026-12-06T17:59:32Z | <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/adhocs/3671annualsurveyofhoursandearningsasheestimatesofmedianhourlypayexcludingovertimeforemployeejobsbysingleyearofemployeeageofthoseaged16to251997to2025> |
| `boe-effective-rates-notes` | CHANGED | 200 | 2026-12-06T17:53:39Z | <https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?CodeVer=new&xml.x=yes&Datefrom=01/Jan/2016&Dateto=31/Jan/2016&SeriesCodes=CFMZ6JM&VPD=N&VFD=N&Omit=-G> |
| `hansard-ni-1992` | CHANGED | 200 | 2026-12-06T17:53:36Z | <https://api.parliament.uk/historic-hansard/written-answers/1992/nov/12/national-insurance> |
| `gov-employer-rates-2025` | CHANGED | 200 | 2026-12-06T17:53:50Z | <https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2025-to-2026> |

## Publisher pages opened beyond the 179

| URL opened | HTTP | final URL if redirected | opened (UTC) |
|---|---|---|---|
| <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/longterminternationalmigrationprovisional/latest> | 200 |  | 2026-12-06T18:04:41Z |
| <https://digital.nhs.uk/data-and-information/publications/statistical/nhs-workforce-statistics> | 403 |  | 2026-12-06T18:04:56Z |
| <https://www.gov.uk/government/publications/benefit-expenditure-and-caseload-tables-2026> | 200 |  | 2026-12-06T18:04:56Z |
| <https://www.gov.uk/government/collections/benefit-expenditure-tables> | 200 | <https://www.gov.uk/government/collections/benefit-expenditure-and-caseload-tables> | 2026-12-06T18:04:57Z |
| <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/bulletins/annualsurveyofhoursandearnings/latest> | 200 |  | 2026-12-06T18:04:57Z |
| <https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/allemployeesashetable1> | 200 |  | 2026-12-06T18:04:59Z |
| <https://obr.uk/> | 200 |  | 2026-12-06T18:04:59Z |
| <https://obr.uk/efo/> | 200 | <https://obr.uk/efo/economic-and-fiscal-outlook-march-2026/> | 2026-12-06T18:05:00Z |
| <https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/timeseries/ukpop/pop> | 200 |  | 2026-12-06T18:05:00Z |
| <https://www.gov.uk/government/collections/english-housing-survey> | 200 |  | 2026-12-06T18:05:01Z |
| <https://www.nato.int/cps/en/natohq/topics_49198.htm> | 200 | <https://www.nato.int/en/what-we-do/introduction-to-nato/defence-expenditures-and-natos-5-commitment> | 2026-12-06T18:05:01Z |
| <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/latest> | 200 |  | 2026-12-06T18:05:01Z |

## Limits

- The site was not built and no project code was run. "Effect on the site" comes from reading `builder/` at C; line numbers refer to C.
- HTML pages were compared by data-file link set, with a visible-text comparison as an extra. A wording change inside a page with no quoted passage would show only as "visible text changed".
- `.ods`, `.pdf`, `.zip` and `.xls` files were all SAME, so no binary comparison was needed for them.
- The 179 sources are those in `sources/manifest.json`. Files under `data/payers/raw/` and `reference/` are outside it and were not checked.
- The fetcher follows redirects; a redirect to another host is not separately rate limited.
- 11 Nomis definition files will always classify as CHANGED because the response carries its own timestamp. A re-run should give the same classifications; an ONS or OECD release after 6 December 2026 could change more.

## Re-run

```
python3 -I docs/standins/audits/audit-18/pre-audit/source_drift.py --verify-retained
python3 -I docs/standins/audits/audit-18/pre-audit/source_drift.py --only nomis-ashe-places,sfc-asc-appendix-2026,imf-weo-debt
```

A run with `--only` prints its classifications and does not overwrite the result file unless `--out` is given.
