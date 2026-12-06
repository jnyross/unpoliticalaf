# Independent re-check of #266: economy-options and leaving-uk fact check

Date: 6 December 2026. Checked: draft PR #266, branch `sprint/2026-12-06-options-leaving-factcheck` at head `2413beb1e4f3b4a6690a107c05302a25334421e0`, which had not moved when this check ran. Candidate: `190fd460b8a8cd6ee8cf1c07db8f6e3924934ba8`. https://unpoliticalaf.vercel.app/build.json (HTTP 200, fetched 2026-12-06T18:21:45Z) reports that commit.

This is evidence only. It changes nothing on the site and must not merge to `main`.

## The answer

#266's Material findings hold up. I re-opened every source myself and reached the same three underlying issues on the same six rows. My verdicts differ from #266 on 6 rows, all on economy-options and all Minor to Supported. In each of the six, both checks found the same facts and differ only on how serious they are. None of the six is near the Material line.

| Page | Rows | Verdicts confirmed | Verdicts overturned | Re-check: Supported / Minor / Material / Unverifiable |
|---|---|---|---|---|
| economy-options.html | 37 | 31 | 6 (all Minor to Supported) | 29 / 6 / 2 / 0 |
| leaving-uk.html | 40 | 40 | 0 | 34 / 2 / 4 / 0 |

### Corrected list of Material items

This list is the same as #266's.

1. **Row 18, economy-options: the triple lock.** The page says moving to earnings uprating "would save about £16 billion a year compared with keeping the triple lock, about 0.5% of GDP a year". The IFS article (dated 9 September 2026) says: "The triple lock has increased annual spending on the state pension by around £16 billion, compared with uprating in line with average earnings growth since 2010." It also says that "the triple lock’s ratcheting effect permanently locks in increases in spending". The £16 billion is the extra cost already built up since 2010. It is not a yearly saving from switching now. The IFS forward figures are "a further £600 million per year by 2029–30" (on OBR forecasts) and "by 2050 keeping the triple lock would, in expectation, cost around £20 billion per year in today’s terms", with a range of £5 billion to £40 billion. Set against the 2029-30 figure, the page's saving is more than 25 times too large. **Confirmed Material.** The IFS article returns 403 to curl, so I read its text through zread.
2. **Row 30, economy-options: the grid figure.** The page says "£58 billion ÷ GDP of about £3 trillion ≈ 1.9% of GDP by 2035". The plan's Economic Impact Report gives "£58.1 billion of cumulative UK GVA (2026 prices, net present value, discounted at 3.5%)" for 2026 to 2035. It gives "between £6.7 billion and £7.5 billion of annual GVA in 2035". It also says: "These annual GVA estimates should not be compared directly with the £58.1 billion headline figure, as the latter represents the cumulative net present value of GVA supported over the entire 2026-2035 investment period, rather than economic activity in a single year." On the page's own £3 trillion, the 2035 annual level is about 0.2% to 0.25% of GDP, so 1.9% is about eight times too high. **Confirmed Material.** The mitigating facts #266 lists also hold: the option is unranked, and the page says it is not comparable.
3. **Rows 39, 40, 41 and 47, leaving-uk: the ONS revision.** The ONS workbook says it was "originally published at 9:30 a.m. on 26 November 2026". Its Table 5 shows emigration for the year ending December 2025 as "642000" in the May 2026 initial estimate and "672000" in the November 2026 revised estimate, a rise of 30,000. Table 1 gives 680,000 for the year ending December 2024. The fall is therefore 8,000, not 38,000. In the page's table, non-EU+ moves from 278,000 to 295,000 and EU+ from 118,000 to 130,000. British nationals stay at 246,000. **Confirmed Material: one underlying issue across four rows.** The page was correct when frozen. It went out of date 15 days later.

### Answers to the brief's specific questions

- **Row 18.** Is the IFS £16 billion the cumulative extra cost since 2010 rather than a yearly saving from switching now? **Yes.** Are the forward figures about £0.6 billion a year by 2029-30 and about £20 billion a year by 2050? **Yes**, quoted above.
- **Row 30.** Does the Economic Impact Report give £58 billion as a ten-year cumulative figure and £6.7 billion to £7.5 billion as the 2035 annual figure? **Yes**, quoted above.
- **Rows 39, 40, 41 and 47.** Did the ONS revise emigration for the year ending December 2025 from 642,000 to 672,000 on 26 November 2026? **Yes**, in workbook Table 5. British nationals were not revised.
- **The 14 Minor rows.** I confirmed 8 as Minor: 10, 12, 20, 29, 33, 36, 48 and 67. I graded the other 6 as Supported: 1, 9, 16, 25, 34 and 35. The table below explains each.
- **Page quotes on the live pages.** The check script searches the live text for every page_quote. Its result is in the PR body.

## Disagreements with #266

| n | Page | page_quote (start) | #266 | Re-check | Reason |
|---|---|---|---|---|---|
| 1 | economy-options.html | Ways to improve the UK economy: ten options | Minor | Supported | same fact (11 option rows under a "ten options" title); I graded it Supported because the page groups the two property-tax rows as one option. Severity-threshold difference only. |
| 9 | economy-options.html | Net migration higher than the OBR's baseline | Minor | Supported | #266 objects that the page never gives the scenario size (200,000 a year) or that the baseline is the March 2024 forecast. True on my copy of the live page; I judged the label itself accurate. Severity-threshold difference only. |
| 16 | economy-options.html | up to £290 million of GDP for every 10,000 mothers. | Minor | Supported | same fact (paraphrase shown as "Wording in the source"); #266 also notes the CBI dates its analysis to March 2023 while the page says the year is not stated, which my copy confirms ("conducted in March 2023"). I graded the figure, which is right. Severity-threshold difference only. |
| 25 | economy-options.html | £15 billion ÷ GDP of about £3 trillion ≈ 0.5% of GDP a year. | Minor | Supported | same fact (2030-31 England revenue over present-day GDP). I judged the result still rounds to about 0.5%. Severity-threshold difference only. |
| 34 | economy-options.html | OBR, Fiscal risks and sustainability, July 2023 | Minor | Supported | same fact (listed source with no claim attached). I graded the citation, which is accurate. Severity-threshold difference only. |
| 35 | economy-options.html | Resolution Foundation, Home economics (2026) and its press release | Minor | Supported | #266 notes this entry and "Broken housing taxes (press release)" link the same press release and the Home economics report is not linked. My copy of the live HTML confirms both Sources entries point to the same press-release URL. I graded the citation text, not the link. Severity-threshold difference only. |

All six cover the same facts as #266. The difference is grading. #266 counts a citation or label problem as Minor even when the figure is right. I counted it as Supported when the claim itself was accurate. Neither grading changes any Material item.

## Other points from the re-check (verdicts agree with #266)

- **Row 36.** The site-wide footer says "Unpolitical is an independent guide built only from official UK statistics". That is not true on economy-options, which relies on think tanks, a CBI draft, an industry plan and a non-government website. Both checks graded it Minor.
- **Row 12.** "Getting people on long-term sick leave back into work" mislabels the OECD's "activation of the long-term sick". People on sick leave are employees absent from a job. The long-term sick are mostly out of work. Graded Minor.
- **Row 29.** The edie article does not contain "210,000 jobs". The plan's report says "up to £58 billion of Gross Value Added and 211,000 jobs", with a range of 189,000 to 211,000. Graded Minor.
- **Outside this unit's pages.** The same Table 5 revises net migration for the year ending December 2025 from 171,000 (May 2026) to 167,000 (November 2026). That supports #266's side note about immigration.html, which I did not check.

## How it was done

1. **Blind pass.** I fetched the 20 distinct `source_url`s with curl, using a browser User-Agent, and saved each body with its HTTP status, fetch time and sha256. For each row, I read only `n`, `page`, `page_quote` and the source key, then searched my own copy of the source. Text conversion:
   - HTML: scripts and styles removed, tags stripped, entities unescaped, whitespace collapsed.
   - PDF: `pdftotext -layout`, with whitespace collapsed.
   - The ONS `.xlsx`: read with Python `zipfile`. Cells are joined with ` | ` and rows with a space.
2. **The two 403 sources.** The OECD web chapter and the IFS article return 403 to curl. I read them through `zread`, the sprint's reader proxy. Their `recheck_sha256` is the sha256 of the zread copy. The note on each of those rows also gives the curl 403 status, time and body hash. For OECD Table 1.1, the rows cite the OECD PDF edition, which returns HTTP 200.
3. **Quotes.** Each `recheck_source_quote` was cut programmatically from my normalised copy using start and end anchors, so it is a verbatim substring of that copy. For the workbook, a quote is my rendering of cells, not a sentence from the publisher.
4. **Comparison.** I compared my verdicts with #266's only after writing all 77. For the six disagreements, I then read #266's notes and re-checked the extra points they raise. I kept my blind verdict and added the comparison to `recheck_note`.

## Every distinct URL opened

| # | URL | curl status | fetched (UTC) | sha256 of curl body | rows |
|---|---|---|---|---|---|
| 1 | https://unpoliticalaf.vercel.app/economy-options.html | 200 | 2026-12-06T18:21:34Z | df8b4979550c79b02bfed3f4ae2339a57469e5a734c2899a6f6671a300477ee2 | 1, 6, 36 |
| 2 | https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/07/oecd-economic-surveys-united-kingdom-2026_c652da94/aa997c6e-en.pdf | 200 | 2026-12-06T18:21:35Z | 2a46fcb864791b5c2bfb2bae4452a51838245208ce8f3181d4638ff5fab33d30 | 2, 3, 4, 7, 12, 14, 32 |
| 3 | https://www.oecd.org/en/publications/oecd-economic-surveys-united-kingdom-2026_aa997c6e-en/full-report/strengthening-growth-while-ensuring-fiscal-sustainability_81c7c25f.html | 403 (text read via zread at 2026-12-06T18:21:50Z, zread copy sha256 fb57cb86c0a62cb692fe2e947b045b1116e7fdab5116f33e94aeef3709f6e72f) | 2026-12-06T18:21:36Z | 6c2fb5e06970e38a34c2e289334a81e7315e43e65c59c98638846e8044cbb2a2 | 5, 28 |
| 4 | https://obr.uk/box/net-migration-forecast-and-its-impact-on-the-economy/ | 200 | 2026-12-06T18:21:36Z | 452ce89af8b9905200ff1cedeef11e1c98eacb9d71ba8302989287b931a63eac | 8, 9, 10, 11, 33 |
| 5 | https://www.resolutionfoundation.org/app/uploads/2024/09/Growth-Mindset.pdf | 200 | 2026-12-06T18:21:36Z | 89cdabde13f7c628e7f41cae7ae45c78fbc27cc1a9f74dbcdb17315807fb9a7b | 13 |
| 6 | https://www.cbi.org.uk/media/iqzlrkfd/childcare-gdp-static-dynamic-estimates.pdf | 200 | 2026-12-06T18:21:37Z | e84e1e9e03a9c69e54d55d4f3eb3abe63fc12c71301a6a46d89ced8aedec8523 | 15, 16, 17 |
| 7 | https://ifs.org.uk/articles/what-do-you-need-know-about-triple-lock | 403 (text read via zread at 2026-12-06T18:21:54Z, zread copy sha256 6a3aaad3e48af053694ca46043a43f6d16bae7c2721ac47d9f18f32a84795684) | 2026-12-06T18:21:37Z | 6bb6aa2eae54ed1ec93b1645c9dac5606860eeaca9552e2a8a431becfe3d99f8 | 18, 19, 20 |
| 8 | https://www.resolutionfoundation.org/press-releases/broken-housing-taxes-mean-londoners-are-under-paying-by-3-1-billion-with-the-rest-of-england-over-paying-in-return/ | 200 | 2026-12-06T18:21:38Z | 64568dcf5709029b741ae1243e7aa5f49974c133e2145f36729cabf5bba1b4ad | 21, 22, 23, 24, 35 |
| 9 | https://www.resolutionfoundation.org/app/uploads/2026/09/home-economics.pdf | 200 | 2026-12-06T18:21:38Z | da995916b33f8d828373e9581ef557120463a961060562dd519e783dd6efced6 | 25 |
| 10 | https://www.taxexpenditures.org/2025/12/15/tax-expenditures-in-the-united-kingdom-an-international-perspective/ | 200 | 2026-12-06T18:21:39Z | fcec87965e23a0ebda8c42077e8c1e1d3c3cee09f13d2260ffefcaa603033425 | 26, 27 |
| 11 | https://www.edie.net/electricity-network-investment-could-unlock-58bn-for-uk-economy-industry-plan-finds/ | 200 | 2026-12-06T18:21:40Z | da7aff16af18623ce3f16fff33d6e7fc862600df8b2bdbbca32ed2383a3aca56 | 29 |
| 12 | https://networksgrowthplan.com/assets/files/ensgp-economic-impact-report.pdf | 200 | 2026-12-06T18:21:41Z | 72f9f8ae92dc2bef557857ef14de7b5454bc1cd0df6a8d0f317ab0eb065e4f94 | 30, 31 |
| 13 | https://obr.uk/docs/dlm_uploads/Fiscal_risks_and_sustainability_report_July_2023.pdf | 200 | 2026-12-06T18:21:41Z | 718717fda3bbfea976e9063c0488ebca2286b570549d0629b58f9c87ec1671bb | 34 |
| 14 | https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ | 200 | 2026-12-06T18:21:42Z | f5b2b9f2af63647cde889fa6c3508f5705925295b74912c68caa28dd37e64aa5 | 37, 75 |
| 15 | https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/longterminternationalmigrationprovisional/yearendingdecember2025 | 200 | 2026-12-06T18:21:42Z | 72c5a9700dc6d1401dfc4fa5f0a6da25a21f20f84e259ace269222ae351f84f1 | 38, 42, 49, 50, 51, 52, 58, 61, 76 |
| 16 | https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/populationandmigration/internationalmigration/datasets/longterminternationalimmigrationemigrationandnetmigrationflowsprovisional/yearendingjune2026/nov2026publicationspreadsheetfinal.xlsx | 200 | 2026-12-06T18:21:43Z | 589660bb050a4706aecb79c5615e2cdac1cb259b3d76ee67d774c1b47127cafc | 39, 40, 41, 47 |
| 17 | https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/articles/ukemigrationexplainedwhatweknowaboutbritsmovingabroad/2026-05-21 | 200 | 2026-12-06T18:21:43Z | e8dd5959837a4f17c05c4d354d5200cef5c9e25b8448e55702efa76e6a8f0211 | 43, 44, 53, 54, 55, 56, 57, 59, 60, 71 |
| 18 | https://www.gov.uk/government/statistics/statistics-on-non-domiciled-taxpayers-in-the-uk/statistical-commentary-on-non-domiciled-taxpayers-in-the-uk | 200 | 2026-12-06T18:21:44Z | e56ea87dc05bba0be0d21821e9de7d0c1aa084f2e916fc19409401c00a41a48b | 45, 46, 62, 63, 64, 65, 66, 67, 68, 69, 70, 73, 77 |
| 19 | https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/longterminternationalmigrationprovisional/latest | 200 | 2026-12-06T18:21:44Z | f79b9c130b3dcf8021a4dbc92dc8034ec9693b2df91a2a9c2bfbcbce9efb2029 | 48, 72 |
| 20 | https://unpoliticalaf.vercel.app/leaving-uk.html | 200 | 2026-12-06T18:21:44Z | 164ee1798c80c5474c963b6cff4655f1e24ce9730da10af8d75c820220652867 | 74 |
| - | https://unpoliticalaf.vercel.app/build.json | 200 | 2026-12-06T18:21:45Z | bd7e168c1696ef4b7999187203d396db876dc00c8baf3d9ba60b1d22ab94fb8d | build check only |

## Limits

- **Not fully blind.** The brief and the #266 PR body named the Material rows and #266's reasons before I started. While looking for #266's verdict definitions, a grep of the original `.md` also showed me #266's verdicts for rows 17-21, 29-33 and 38-50.
  - I had already written my own verdicts for rows 18, 19, 20, 29, 30 and 31.
  - For rows 17, 21, 32, 33, 38-44 and 46-50, I saw #266's verdict before writing mine.
  - For the Material rows, the independence lies in re-opening and reading each source myself, not in being unaware of the claim.
- **Same model family.** This second agent is also Claude. It is an independent session, not an independent model.
- **zread-only sources.** The IFS article (rows 18-20) and the OECD web chapter (rows 5, 28) block curl. Their quotes were checked against my saved zread copy only. The check script lists them and does not re-verify them.
- **Hashes will drift.** HTML pages will hash differently on a later fetch because of cookie banners, embed ids and "latest release" banners. The PDFs and the workbook should hash the same unless the publisher replaces them.
- **The "latest" ONS link moves.** https://www.ons.gov.uk/.../longterminternationalmigrationprovisional/latest now serves the 26 November 2026 bulletin. It will serve a different bulletin after the next ONS release, which the bulletin dates to 27 May 2027.
- **PDF layout.** `pdftotext` interleaves two-column layouts, so some PDF quotes are fragments, such as row 32.
- **Coverage.** I checked only the 77 rows. I did not search the pages for claims that #266 has no row for, and I did not re-run #266's heading-coverage or external-link counts.
- **Grading is judgement.** The Supported/Minor line is a judgement call. The Material verdicts rest on figures quoted above, not on wording preferences.

The check command and its output are in the PR body.
