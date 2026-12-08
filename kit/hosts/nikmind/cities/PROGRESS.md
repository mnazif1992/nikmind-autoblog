# City and country pages of iranian.nikmindclinic.com: rewrite progress

A new chat that is asked to continue the city and country pages (it might be told «صفحه‌های شهر، ادامه»)
should read this file first. Then it does the next group in the table below, the same way.

## Rules (agreed with the user, 13 Azar 1405)

- Pages must **not** look alike. The page shape is not fixed: headings, order, length and angle come from the city itself.
  Only these parts are on every page: the answer in the first 2–3 lines, booking buttons and form, local crisis numbers,
  a row of 4–6 therapists (Dr. Meysam Nikdanesh always first), 3 of the 5 Google reviews, and 4–6 FAQs about that city.
- Pieces of the first outline that can be used where they fit: time difference with a live clock, the Iran-born
  population from the country's statistics office, the local health system, free local services, the city's own
  pressures seen through a therapist's eyes, community/students, NikMind's own card, crisis numbers, blog links.
- Write each city's challenges as a psychotherapist would see them, grounded in real facts with sources. Never claim
  clinic data that does not exist (no "our clients from X mostly…"). Every number comes from a page actually opened.
- No prices: no local psychologist fees and no NikMind fees. It is fine to say a NikMind session usually costs less
  than an uncovered private session in that country (no figures).
- Facts the clinic confirmed: sessions are 45 minutes; the first 20-minute conversation is free (do not call it a
  "clinical supervisor" session); student discount exists (details on WhatsApp); refunds are processed within 72 hours;
  free therapist change; letters/certificates for insurers on request; hours 9:30–22:30 Tehran time, every day.
- Licence wording: therapists hold licences from Iran's Psychology and Counselling Organization or the Medical Council.
  Do not stress that they are "not registered in your country".
- Payment methods: one sentence with a link on country pages only (`/#faq`, `/en/#faq`), never on city pages.
- In Persian, always write «پرت استرالیا», never «پرت» alone. No competitor names. The site addresses the reader as «تو».
- Similar city pairs (Malmö/Gothenburg, Rotterdam/The Hague, Cologne/Düsseldorf, Stuttgart/Frankfurt, Ankara/Istanbul …)
  all stay; write what really differs. If a city truly lacks material, ask the user before any 301.
- English pages are written for English readers (second generation, mixed couples), not translated line by line.
- **Session times (user, 13 Azar 1405):** the clinic books clients at any hour that suits them. Do not stress time differences or
  say sessions happen only in the local morning/evening, and do not print the clinic's working hours. The live clock (city beside
  Tehran) stays: one `clock_block()` at the end of the first section of every city page (and New Zealand's country page), with the
  line «وقت جلسه را هر ساعتی که برایت راحت باشد می‌گذاریم». The FAQ line is: «هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت {شهر} هماهنگ می‌کنیم…».
  (Edmonton's dark winter mornings stay, because they are about mood, not session times.)

## How it works

- Content: `cities/<group>_<city>.py` (helpers in `lib.py`) → `python3 build.py <group>` → `<group>.json`.
- Script: `../cities-pages.py <group>.json` replaces the city block (#city … up to #how), switches off the shared
  home blocks (how, precounsel, services, licensed, pricing, latest-articles) as hidden stubs that keep their ids,
  picks therapists (`data-pick` + a small patch of the render line), trims DATA.reviews, swaps the FAQ in the
  visible HTML, FAQPage JSON-LD and DATA.faqs, rewrites hero lines, meta/og description, therapist and FAQ headings
  and the final CTA, checks, backs up to /home/mrnazif/backup-cities-<time>/ and updates the sitemap lastmod.
- Local test: snapshot pages are on branch `snapshot-iranian` (`out/…`, from 18 Nov, older than live; some newer
  therapists are missing there, which only shows as a note). Copy them to a temp root and run
  `python3 ../cities-pages.py <group>.json /tmp/root`, then render with headless Chrome (no JS errors, sections, FAQ count).
- Google reviews: the live site shows only the rating (۴.۹ / 4.9), never the review count (decided earlier). The snapshot is older
  and still says «از ۱۵۲ نظر واقعی در گوگل»; the script doesn't touch that text, so live pages stay right, but a preview built from
  the snapshot must strip the count first (hero «از نظرهای واقعی در گوگل», reviews «نظرهای گوگل», contact «۴.۹ در گوگل»; EN alike).
- Preview: `python3 preview.py <group>.json <snapshot-root-after-the-run> <out.html> "<title>"` builds one self-contained page
  (site CSS and icons from the snapshot, live links, no review count); copy it under /home/claude and publish it as an artifact.
- Similarity check: 5-word shingles over the visible text of all 51 city pages per language; report the share of
  shingles found on ≥80% of pages ("template") and overlap with the closest page.
- Server run (one block, by the user, as meysam or mrnazif):
  `cd /tmp && curl -fsSLO https://raw.githubusercontent.com/mnazif1992/nikmind-autoblog/<sha>/kit/hosts/nikmind/cities-pages.py && curl -fsSLO https://raw.githubusercontent.com/mnazif1992/nikmind-autoblog/<sha>/kit/hosts/nikmind/cities/<group>.json && sudo -u mrnazif python3 /tmp/cities-pages.py /tmp/<group>.json`
  Then check the live pages in Chrome.

## Groups

| Chat | Pages (each FA + EN) | Status |
| --- | --- | --- |
| 1 | Australia: Perth, Sydney, Melbourne, Brisbane, Adelaide + country page | live 13 Azar 1405 (commit 7094c72, backup /home/mrnazif/backup-cities-20261204-192531), checked in Chrome |
| 2 | Canada: Toronto, Vancouver, Montreal, Ottawa, Calgary, Edmonton + New Zealand: Auckland + both country pages | live 13 Azar 1405 (commit c193236, backup /home/mrnazif/backup-cities-20261204-200243; Australia re-run in the same go), checked live |
| 3 | USA part 1: Los Angeles, Orange County, San Diego, San Francisco, Seattle, Houston | live 13 Azar 1405 (commit 849a26e, backup /home/mrnazif/backup-cities-20261204-202830), checked live (LA, SF EN) |
| 4 | USA part 2: Dallas, Chicago, Boston, Atlanta, Washington DC, New York + USA country page | live 14 Azar 1405 (commit 27a7277, backup /home/mrnazif/backup-cities-20261204-205110; preview https://claude.ai/artifact/GkqpnMaFcVLz14yLVv7t6H), checked live: 14/14 pages, FAQ 5 = JSON-LD 5, 3 reviews, picks incl. aliakbar-askari, no review count |
| 5 | Germany (7 cities), Austria (Vienna), Switzerland (Zurich) + country pages | live 14 Azar 1405 (commit ecb063a, backup /home/mrnazif/backup-cities-20261204-211816; preview https://claude.ai/artifact/HaiRcts5Lw8unprqfky4tm), 24/24 written, sitemap lastmod 24; checked live (Berlin FA, Zurich EN, Germany FA): new content, right FAQ count, picks, no review count |
| 6 | UK (London, Manchester), Netherlands (Amsterdam, Rotterdam, The Hague), Belgium (Brussels), France (Paris), Italy (Milan) + 5 country pages | live 14 Azar 1405 (commit 90051d5, backup /home/mrnazif/backup-cities-20261204-214610; preview https://claude.ai/artifact/FzgVwLrxM6osYzGrfP6cXX), 26/26 written, sitemap lastmod 26; checked live (London FA, Rotterdam EN, Netherlands FA): new content, 5 FAQs, picks with Dr. Nikdanesh first, no review count, removed content absent |
| 7 | Sweden (Stockholm, Gothenburg, Malmö), Norway (Oslo), Denmark (Copenhagen) + 3 country pages | written 14 Azar 1405 (build group `nord`, preview https://claude.ai/artifact/37ZjNeZ4vCecvi6VcQsFb7), local test 16/16 written, 5 FAQs, 3 reviews, no JS errors; **live 14 Azar 1405** (server: WRITTEN 16, LEFT 0, sitemap 16, backup /home/mrnazif/backup-cities-20261205-005149; Gothenburg FA and Denmark EN checked live) |
| 8 | Turkey (Istanbul, Ankara), UAE (Dubai, Abu Dhabi), Armenia (Yerevan) + 3 country pages | written 15 Azar 1405 (build group `me`, preview https://claude.ai/artifact/TgZSZMokBvGo6LV4K1bLq9), local test 16/16 written, FAQ = JSON-LD, 3 reviews, no JS errors; **live 15 Azar 1405** (commit a2186c4, server: WRITTEN 16, LEFT 0, sitemap 16, backup /home/mrnazif/backup-cities-20261205-011431; Istanbul FA, Yerevan FA and UAE EN checked live: new content, 5 FAQs, picks with Dr. Nikdanesh first, no review count, old text gone) |

All 51 city pages and their country pages are covered by groups 1–8. Group 8 is live, so the rewrite of all city and country pages is complete.

## Australia: angles used (so later groups don't repeat them)

- Perth: FIFO families, small and highly educated community (54.5% degree), grief from a distance.
- Sydney: largest community, burnout/rent/commute/money in couples, why online when local Farsi therapists exist.
- Melbourne: lowest citizenship share (53.1%), long "temporary" lives, Victoria's free services (Wellbeing Locals,
  Partners in Wellbeing), students, grey winter, remote work.
- Brisbane: newer community (~60% citizens, 56.5% degree), visa waiting, first year in a spread-out city.
- Adelaide: regional visa (3 years), skill mismatch (Flinders: 32% SA state-sponsored), Iranian Association since 1987,
  24/7 Urgent Mental Health Care Centre.
- Australia: Better Access + Nov 2025 MyMedicare change, Medicare Mental Health Centres + TIS interpreter, OSHC, payment line.
  (Time cards and clocks were removed from all Australia pages on 13 Azar; they go live with the group 2 run.)

Similarity after the rewrite (local test on the snapshot, Persian): template share 67–76% → 32–42%;
overlap with the closest page 79–91% → 33–45%. English: 32–41% and 33–45%.

## Canada and New Zealand: angles used

- Toronto: York Region (Iran 2nd birthplace of recent immigrants, 5,290), comparison in a big
  community, "Canadian experience" and survival jobs, OSP (self-referral), ConnexOntario, Good2Talk, psychiatrist + English report for the GP.
- Vancouver: North Shore (a therapist outside your circle), friends leaving for Alberta
  (37,650 vs 22,400 in 2023), MSP wait, 310-6789, Here2Talk, rent and couples.
- Montreal: three-language fatigue, Bill 96 six-month rule (health exception), RAMQ wait, two-stage immigration wait, 811 option 2, PQPTM,
  children as interpreters, 1-866-APPELLE.
- Ottawa: Ottawa/Gatineau split (two provinces), no Iranian embassy since 2012, recent immigrants 3.1%→4.4%, quiet government town,
  Counselling Connect, OSP via The Royal, Distress Centre 613-238-3311.
- Calgary: second migration (record 55,107 in 2023), the partner who didn't want to move, kids changing schools, energy-sector layoffs,
  Distress Centre 403-266-4357.
- Edmonton: ~10 am winter sunrise after Alberta Time, graduate students, the accompanying partner, Access 24/7, newcomer counselling (EMCN).
- Auckland: home a full day away, news from Iran arriving at night, 3,984 Iranian/Persian (2023), AEWV tied to
  employer, Access and Choice at the GP, 1737.
- Canada page: 213,160 Iran-born, Iran 9th birthplace of recent immigrants (4th in 2016), province-by-province summary.
- New Zealand page: city counts (Auckland, Christchurch, Wellington, Hamilton), Access and Choice, 1737, payment line.

Similarity after the rewrite (local test, Persian / English): template share 34–41% / 35–42%; closest page 40–46% / 41–48%.

## USA part 1: angles used

- Los Angeles: Pew 2026 (230,000 in the LA metro, incl. OC), Farsi is one of LA County DMH's 13 threshold languages, the aging first
  generation (Chapman 2026: ~27% aged 60+), the sandwich generation, couples and "what people will say", LA County Help Line (800) 854-7771.
- Orange County: Irvine 11,230 (3.6%), Laguna Niguel ~5%, OC ~37,000 (ACS 2019–23 via Neilsberg), the teen who must be "the best",
  the parent who gave up a career, three generations nearby, cross-cultural marriage, OC Links (855) 625-4657 with Farsi-speaking navigators.
- San Diego: single-entry student visas + the June 2025 entry ban (grief without a funeral), PhD/postdoc dependence (Pew 25,000; Chapman:
  postsecondary teachers 3rd most common job), ACL (888) 724-7240 = local 988 with a Farsi brochure, campus counselling.
- San Francisco: Pew SF 40,000 + San Jose 30,000, H-1B 60-day grace period (USCIS), money stress on two incomes, H-4 spouse, burnout,
  SF access line (415) 255-3737 and Suicide Prevention (415) 781-0500, Santa Clara (800) 704-0900, company EAP.
- Seattle: 226 cloudy days (Redfin/NOAA), Seattle Freeze + PEMCO 2019, ~15,000 in Washington state (Chapman), seasonal pattern,
  endless performance reviews, Crisis Connections (866) 427-4747, WA Warm Line (877) 500-9276.
- Houston: Texas 16.5% uninsured in 2025 (TPR, Census), Hurricane Beryl (~2.2 million CenterPoint customers without power, July 2024),
  Texas ~55,000 (Pew), children scared of storms, teens between two cultures, Harris Center 713-970-7000.
- English pages name the therapists who see clients in English (Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh, Dr. Mohammad Ghazanfari).
- Not used yet (left for group 4 / the USA country page): green-card backlog, college admissions pressure, burnout in New York, Boston imposter syndrome.

Similarity (local test on the snapshot with the au, ca and us1 runs applied; visible text without header/footer and switched-off blocks,
so the numbers run a little lower than the earlier ones): Persian template share 24–29%, closest page 36–41%; English 28–35%, 38–47%
(Toronto measured the same way: 27% / 39%). On the snapshot aliakbar-askari is not pre-rendered (San Francisco shows 5 cards there, 6 live).

## USA part 2: angles used

- Dallas: second migration from California (Texas REALTORS: ~77,000 Californians in 2024, top source), grief you think you have no right to,
  DFW ~6,000 (2000) → ~30,000 in Plano/Frisco/Allen/McKinney (Wikipedia), car-dependent suburbs isolate the non-driving spouse/parent,
  two counties two lines: NTBHA 866-260-8000 (Dallas), LifePath 877-422-5939 (Collin).
- Chicago: small but diverse community (Encyclopedia of Chicago: 6-10k city, up to 30k metro; Azeri, Kurds, Baháʼís, Iranian Jews), Assyrians
  from Urmia since the 1890s, Wilmette the only Baháʼí temple in North America, layered identity, couples from two families, free CDPH mental
  health centers regardless of insurance/status (312-747-1020, 211).
- Boston: >82,000 international students, 17.6% of enrolment, highest share (Boston Indicators), imposter syndrome, ABH Nov 2026 brief:
  adults 8.6 weeks / children 19.1 weeks to first assessment (2024), PhD/postdoc, doctors back in residency, Mass. BHHL 833-773-2445.
- Atlanta: ~8,300 in core metro counties, ~11,000 in Georgia (AJC from Census), kids bullied at school when Iran is in the news (CAIR GA in AJC),
  CDC lost 2,400 positions in 2025 and ~a quarter of staff by year end (FOX 5, KFF Health News), GCAL 1-800-715-4225 answers 988 in Georgia.
- Washington DC: Pew 40,000 metro, Virginia 30,000, security clearance and family in Iran as "foreign influence" (DOHA decisions, one granted,
  one denied), self-censoring contact with home, 54,000 federal jobs lost in 2025 (Brookings via Washington Times), three lines:
  DC Access 1-888-793-4357, Montgomery 240-777-4000, Fairfax CSB 703-573-5679; FAQ on Google Meet and records.
- New York: NYC vacancy 1.4% in 2023, lowest since 1968 (HPD), burnout, Pew 45,000 metro (2nd after LA), Great Neck Mashadi/Tehrani Jewish
  community, matchmaking, divorce "fairly uncommon" (Long Island Press 2025), second generation; NYC 988 (ex NYC Well), NYC Mental Health Connect (Oct 2026).
- USA country page: Pew 750,000, 59% immigrants, 79% naturalised, median age 54 (immigrants) vs 19 (US-born), state counts, travel ban
  (9 June 2025; immediate-relative exception removed 1 Jan 2026, NIAC), USCIS hold 2 Dec 2025 vacated June 2026 (Pitt OIS), insurance, payment line,
  cities grouped by region.

Similarity (local test on the snapshot with au, ca, us1 and us2 applied): Persian template 22-26%, closest page 38-43%; English 25-32%, 45-47%.
On the snapshot aliakbar-askari is not pre-rendered (Dallas and the USA page show one card fewer there).

## Germany, Austria, Switzerland: angles used

- Shared sources in `de_common.py`; the build group is `de`. Similar pairs: Cologne = settled community waiting (6,085 flat, ~12-month wait for a naturalisation appointment);
  Düsseldorf = growing newcomers (4,765 → 5,110 in 2024), doctors waiting for Approbation (IW: health care 11.2% of Iranian employees; NRW report on language).
  Frankfurt = services, long hours, airport farewells, consulate closed Nov 2024; Stuttgart = car-industry layoffs (Bosch ~13,000, Schwieberdingen 1,750), identity tied to the job.
- Berlin: 50% one-person households (Mikrozensus 2025, Friedrichshain-Kreuzberg 59.2%), Iranian naturalisations 872 → 1,619 (5th group), Berliner Krisendienst 030 390 63 00.
- Hamburg: 12,271 Iranian nationals end 2025, 865 naturalised in 2025, carpet merchants in the Speicherstadt since the 1888 free port, generations and family businesses, Krisentelefon 040 428 11 3000 (hours).
- Munich: KVB median wait 108 days in 2025 (93 in 2019), Germany's priciest rents, 545 Iranian students (WS 2024/25), Krisendienste Bayern 0800 655 3000 with Farsi interpreters.
- Vienna: free clinical psychology on the Kasse since Jan 2026 (145 psychologists, ~2,250 sign-ups in 100 days, up to 4 weeks), InterNations 2022 friendliness last (46% vs 18%), Lautenberg/HIAS transit (33,000+ since 2000, closed Feb 2026), PSD 01 31330.
- Zurich: ETH security screening of applicants from sanctioned countries incl. Iran (~1,250 reviewed, 80+ rejected), KVG Anordnungsmodell since July 2022 (15 + 15 sessions), EIU 2023 joint most expensive, 143 / Aerztefon 0800 33 66 55 / 144.
- Germany page: IW 162,000 nationals, 256,000 immigrants (99,000 naturalised), 40.3% here ≤3 years, 43.3% degree holders; BPtK ~142 days; 116117; consulates closed; payment line.
  Austria page: Kasse 120,700 sessions a year until 2029, Iran 6th in asylum applications 2025 (467), 142 / 147. Switzerland page: doctor's order, ETH, 143 / 147 / 144.
- Not used (no reliable source found): Iranian population counts for Vienna, Zurich and Switzerland; the 2026 war in Iran (earlier groups don't mention it either).

Similarity (local test, all five groups applied): Persian template 19–23%, closest page 37–43%; English 23–28%, 45–50%.
On the snapshot arman-khazaei and aliakbar-askari are not pre-rendered (Cologne, Stuttgart, Switzerland show one card fewer there).

## Open item

On the 12 Australia pages the raw HTML still holds all 5 pre-rendered review cards (the visible page shows the chosen 3,
because the script re-renders from the trimmed DATA.reviews). Cause: the review-track end anchor was wrong
(`crsl-btn next`; the live markup is `carousel-btn next`), fixed after that run. When the next group runs, also trim
the pre-rendered cards of these 12 pages to the authors left in DATA.reviews.
**Resolved and applied live (13 Azar):** step 6 now matches pre-rendered cards to DATA.reviews by author and skips re-trimming a page
that is already trimmed, so re-running `au.json` is safe and fixes those 12 pages. The server block for group 2 runs `au.json` again.

## UK, Netherlands, Belgium, France, Italy: angles used

- Shared sources in `eu_common.py`; the build group is `eu`. `preview.py` now reads the five untrimmed reviews from Stockholm (London is trimmed now);
  when group 7 runs, point it at a page of group 8 (e.g. Istanbul).
- London: Barnet ~12,000 Iran-born (largest in UK, +55% since 2011), a tight community and wanting someone outside the circle; two generations (too British for parents,
  too Iranian for colleagues); NHS Talking Therapies (75% within 6 weeks, avg 50 days first→second); 111 option 2.
  User (14 Azar): no content on Iranian state threats/plots in the UK and no named journalists; no real private persons' names on any page.
- Manchester: asylum dispersal (North West 25 per 10,000, Manchester 1,715 supported, Sept 2026), Iran in the top 6 claim nationalities, 12-month work ban then
  Immigration Salary List only, health professionals may work after 12 months since 26 March 2026; GM 0800 line closed Nov 2025, 111 + text 07480 635134, crisis spaces.
- UK page: Migration Observatory (114,000 Iran-born; 63,000 asylum claims 2016–25; 58% grant 2025), earned settlement 10 years, B2 English for ILR from 26 March 2027, 111.
- Amsterdam: social housing wait 9.8 years (2024), 5,839 + Amstelveen 1,032, 30%→27% expat ruling from 2027, Dutch directness, HAP 088 003 0600.
- Rotterdam: 14 May 1940 bombing and rebuilding as a mirror for Iranians who came after war and displacement (no named person, at the user's request), war-childhood generation now in midlife, two generations, Erasmus;
  HAP Zuid 010 290 9888, De Luisterlijn 088 0767 000.
- The Hague: 520 international organisations (2025, +211% since 2005), over half of residents immigrant background, international schools, Delft 1,263; accompanying partner,
  third-culture kids, contracts ending; Hadoks 070 346 96 69 / 070 210 20 60; ggz 24 weeks.
- Netherlands page: 65,721 Iranian origin (2026; 50,646 first gen, 15,075 second, 16,897 nationals), ggz 101,134 waiting (Oct 2025), 24 weeks, intake 14 vs 4;
  ~1,200 Iranian students unable to receive money (NOS June 2026, THE July 2026; permit tied to enrolment); 113 now free. The war is not mentioned (only sanctions, banks, rial).
- Brussels: 1,250 Iranian nationals + 4,160 Belgians of Iranian origin (Uccle, Jette, Ixelles), "no single Iranian community", 37.2% non-Belgians, Commission 33,000+ staff,
  friendships with an end date; CHS 02 648 40 14, 0800 32 123, 1813, 107; first-line psychology (no amounts).
- Belgium page: ~12,000 Iranian immigrants (CGRS 2023), long-term sick record 576,643 (end 2025), 137,454 depression/burnout (end 2023, +44% in 5 years), 106/107/1813.
- Paris: Rue des Entrepreneurs (15th) since the late 1970s, 5,944 Iranians in France in 1978, ageing exile generation, sociological research on generation gaps (CEMOTI, no author name); Préfecture de police
  case (Dec 2025 appointment set for Sept 2026, three months after expiry), ~119,000 applications a year; 3114, SOS Amitié, SOS Help (English).
- France page: INSEE 21,300 Iran-born (2017), 2,671 Iranian students (2022–23, +36%, 60% women), renewals 117 days in 2025 (58 in 2019), 41% of ombudsman complaints, Mon soutien psy without prescription since May 2025 (no amounts).
- Milan: ~2,800 city / 3,500+ metro, half students (Polimi, Città Studi), permit renewal needs passed exams (1 then 2), single room 704 €/month (rent, not a therapy fee), guilt toward family;
  Telefono Amico 02 2327 2327 / WhatsApp 324 011 72 52.
- Italy page: 23,626 residents (1 Jan 2025, 11,837 in 2019), 83.4% study permits, Milan 3,830 / Turin 3,782 / Rome 2,867; 14,515 students, 10,112 on scholarships;
  SSN voluntary enrolment for students ~150 → 700 €/year (2024); Bonus psicologo (no amounts).

Similarity (local test, all six groups applied): Persian template 21–25%, closest page 39–45%; English 25–28%, 45–48%.
On the snapshot aliakbar-askari is not pre-rendered (Amsterdam, The Hague, Netherlands page show one card fewer there).

## Sweden, Norway, Denmark: angles used

- Shared sources in `nord_common.py`; the build group is `nord`. Population figures come from the statistics offices' own APIs (SCB TAB6646/TAB6030, SSB 09817, DST FOLK1C),
  linked directly so the exact rows can be checked. `preview.py` now reads the five untrimmed reviews from Istanbul; when group 8 runs, point it at a page that stays untouched
  (or keep a copy of the original snapshot root for the preview).
- Stockholm: 12,419 city / 32,852 county (17,421 in 2000), suburbs Solna 2,715, Järfälla 2,650, Sollentuna 2,197; ageing first generation and Persian-language care home Persikan
  in Tensta (2010; 2023 city report), dementia study (second language fades, J Cross-Cult Gerontol 2023); work permit 90% median salary rule (1 June 2026, renewals from 2 Dec 2026);
  Internetpsykiatri (Region Stockholm, open to all Sweden); S:t Göran psychiatric emergency; Mind 90101.
- Gothenburg: more Iran-born than Stockholm municipality (13,332 vs 12,419; 9,418 vs 8,405 in 2000), settled community and midlife; Volvo Cars May 2025 (~3,000 roles,
  ~1,200 jobs in Sweden, ~1,000 consultants; HQ and R&D in Gothenburg), consultant life between projects; Östra psychiatric emergency; 90101, Hjälplinjen 90390.
- Malmö: 4,504 Malmö, 1,518 Lund, Skåne 9,094 (5,100 in 2000); ~21,000 Sweden→eastern Denmark commuters in 2024 (+10%, Region Skåne 2026); Swedish inner-border checks since 2015,
  extended in six-month steps (to 11 Nov 2026); three languages a day; partner left at home; Lund students; Malmö adult psychiatric emergency and BUP Skåne.
- Oslo: 5,309 immigrants + 1,649 Norwegian-born (Bærum 1,199, Asker 701); second generation 25–39: 62.7% degree vs 52.5% (SSB Q4 2023), success as a debt, Janteloven vs pride;
  Rask psykisk helsehjelp (free, no referral, couples sessions in Gamle Oslo); legevakt 116 117 incl. Psykososial akuttjeneste; 113; 116 123; 22 40 00 40.
- Copenhagen: study immigrations 259 (2019) → 2,320 (2024) (ministry answer to Folketing, June 2025); Copenhagen 3,610 + 1,112, Capital Region 11,999 + 2,928 (DST Oct 2026);
  SIRI rules from 1 Oct 2026 (job-seeking stay 3→1 year, no accompanying partner; PhD exempt); long-distance couples; 18–24 free psychologist via regions from 1 Oct 2026 (30-day start);
  Psykiatrisk Center København 38 64 73 60, 1813, Livslinien 70 201 201 (11–05).
- Sweden page: 87,292 Iran-born (end 2025), county split; citizenship 8 years + self-support + knowledge requirement (6 June 2026, no transition; language test by 1 Oct 2027);
  family immigration stricter (1 Oct 2026); work permit rule; vårdgaranti 3/90 days (Östergötland 38% >90 days, March 2025); payment line.
  Norway page: 20,650 + 5,847 (16,462 + 3,999 in 2016), city counts; fastlege → DPS, wait 46 days 2025 (55 in 2024), ~43 in 2026 (FHI); Rask psykisk helsehjelp; payment line.
  Denmark page: 23,337 + 5,491 (17,881 in 2021, 15,817 in 2016), most arrivals on study permits (2,320 of 2,794 in 2024); psychologist subsidy with referral, 18–24 free,
  psychiatrist free; SIRI rules; 1813 / 1818; Livslinien; payment line.
- Not used: the 2026 war and Norway's return suspension/deportation cases (earlier groups don't mention the war either); asylum topics.

Similarity (local test, all seven groups applied): Persian template 21–24%, closest page 35–42%; English 26–28%, 47–51%.
On the snapshot aliakbar-askari is not pre-rendered (Malmö shows one card fewer there).

## Turkey, UAE, Armenia: angles used

- Shared sources in `me_common.py`; the build group is `me`. Blog link titles are read from `site/articles.json`. `preview.py` now takes an optional 5th argument,
  a copy of the snapshot root that no group has run on (the five untrimmed reviews come from its Istanbul page).
- Istanbul: 631,002 foreign residence permit holders (half of Türkiye, Göç İdaresi 12 Nov 2026), the 6.2 quake of 23 April 2025 (184 aftershocks, 100,000+ slept in mosques/schools,
  236 treated, mostly jumping/panic; AP), anticipatory anxiety; Istanbul as the family meeting point (3,050,195 Iranian visits in 2025, visa-free), hosting and repeated goodbyes;
  MHRS 182, YİMER 157 (has Farsi, admin only); no national suicide line, 112, ALO 183.
- Ankara: "the city of files": Canada's Ankara visa office has handled all applications from Iran since April 2012; US Embassy Ankara is one of three IV posts for residents of Iran;
  living between two emails, plan-B fights in couples; 82,281 foreign residents vs 631,002 in Istanbul (quiet, smaller community); Ankara municipality free counselling 0312 666 60 06 (Turkish).
- Türkiye page: 76,876 Iranian permits (5th), TÜİK ~100,000 Iranians in 2025 (via AP), 28,924 students (YÖK, 4th), 1,878 homes bought in 2025 (2nd); short-term permits renewed every
  6 months–2 years, some for 10+ years (AP); closed-neighbourhood limits lifted in practice 5 June 2026 without an announcement (law firm); 112 / ALO 183 / YİMER 157; payment line.
- Dubai: Bastakiya built by merchants from Bastak (early 1900s), ~500,000 Iranians in the UAE (Worrall & Saleh, IMR; 5th largest), a tight community and confidentiality;
  residence tied to the job (30 days–6 months grace after cancellation; employer insurance 30 days in Dubai); DHA basic plan includes mental health since 2021 (no amounts);
  Itma'en 800506 (March 2026, daily 9–24, Arabic/English); 998 / 999 / 800 4673.
- Abu Dhabi: US Embassy Abu Dhabi as IV post for Iran residents; travel ban 9 June 2025 + immediate-relative exception removed 1 Jan 2026 (NIAC); "ambiguous loss" of a frozen plan;
  800-SAKINA 800 725462 (DoH, 3 March 2026, 24/7), Estijaba 800 1717. (The 75-country IV pause of Jan 2026 was ended by court order on 21 Aug 2026, so it is not used.)
- UAE page: ~500,000 (IMR) / ~800,000 (Iranian consul general, Sept 2025); mandatory insurance in all emirates since 1 Jan 2025 but the basic workers' package excludes mental health
  except emergencies (Gulf News); federal mental health law Dec 2023 (confidentiality); attempted suicide decriminalised 8 Oct 2026; MoFA statement of 2 April 2026 on residency rumours
  (neutral, framed as rumour-driven anxiety; flagged to the user); payment line.
- Yerevan: "digital exiles" (Agos via CivilNet, March 2026; NetBlocks: nearly a third of 2026 offline by then), waiting room for a European visa; guilt of the one who is connected,
  half-open suitcase, burnout without walls; YSMU 1,106 international students (2024–25), Iran a main source; Emotional Support Hotline 0800 00 900 (Mon–Fri 9–18, Armenian); 112 since 15 Feb 2026.
- Armenia page: 10,561 residence statuses in H1 2026 (+59%), Iran in the top three for temporary, permanent and special; 90 days in 180 visa-free (MoU); language as the main barrier; payment line.
- Not used: the 2026 war, asylum figures (Armenia ~28% of 358 asylum applications), reports of closures of Iranian institutions in the UAE (opinion piece, unnamed sources).

Similarity (local test, all eight groups applied): Persian template 21–26%, closest page 34–43%; English 27–29%, 46–52%.

## Decision: "40+ therapists" (user, 15 Azar 1405)

The live sites list 37 therapist cards, while pages say «بیش از ۴۰ درمانگر» / "40+ therapists" (also in the city pages' therapist line
«فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست»). The user confirmed 40+ is right for the clinic: some working therapists have no card yet,
and the count reaches 40 within a few weeks. Keep the wording; do not re-run the groups for it. The fix is adding the missing cards.

## Remaining work (after group 8)

1. ~~Add the missing therapist cards~~ **Cancelled (user, 14 Azar 1405):** no new therapists have been added for now.
2. Search Console (iranian.nikmindclinic.com, account nikmind.ai@gmail.com): resubmit the sitemap and request indexing for the rewritten city and country pages.
   **14 Azar 1405:** `/sitemap.xml` resubmitted (accepted; 236 URLs). In Chrome the account is `/u/1` (the default `/u/0` is mnikdaneshpsy@gmail.com, which has no access).
   All 138 city/country URLs checked live: canonical = self, no noindex. Every page inspected was last crawled 20 Nov–3 Dec, i.e. Google still has the
   pre-rewrite version; `/en/cities/sydney/` is "Discovered – currently not indexed". The "Request indexing" daily quota was already used up that day,
   so requests start 15 Azar after the quota resets (around noon Tehran time), about 10 a day, highest-value pages first:
   day 1 usa, los-angeles, toronto, canada, london, germany, istanbul, turkey, dubai, vancouver (FA);
   day 2 australia, sydney, berlin, hamburg, uk, new-york, san-francisco, orange-county, uae, sweden (FA) + /en/cities/sydney/.
   The rest is left to the sitemap. Pages report showed "Processing data" on 14 Azar.
   **15 Azar 1405, day 1:** indexing requested for /countries/usa/, /cities/los-angeles/, /cities/toronto/, /countries/canada/, /cities/london/,
   /countries/germany/, /cities/istanbul/ (quota ran out after 8 requests; USA was sent twice). Next queue (16 Azar, 12:00 Tehran, reminder 11:30):
   turkey, dubai, vancouver, australia, sydney, berlin, hamburg, uk, new-york, san-francisco, orange-county, uae, sweden, /en/cities/sydney/.
   Method that works when screenshots time out: reload the overview for each URL, focus `input[aria-label^="Inspect any URL"]` with JS, type, Return,
   check the shown URL, click the visible "Request indexing" button with JS, read the dialog after ~30 s.
   **16 Azar 1405, day 2:** indexing requested for /countries/turkey/, /cities/dubai/, /cities/vancouver/, /countries/australia/, /cities/sydney/,
   /cities/berlin/, /cities/hamburg/ (quota after 7). The therapy-matching pages (/therapy-matching/, /en/therapy-matching/ and nikmindclinic.com/therapy-matching/)
   were already indexed on 15 Azar, so no request was needed. Last queue (17 Azar, 12:00): uk, new-york, san-francisco, orange-county, uae, sweden, /en/cities/sydney/.
   Note: some requests take ~40 s before the result dialog appears.
   **17 Azar 1405:** this chat's day-3 run did not happen: Chrome was not connected, and a separate daily indexing task (set up in another chat; queue kept in
   the user's notes as "nikmind-indexing") had already used today's quota. The remaining pages (uk, new-york, san-francisco, orange-county, uae, sweden) were
   handed to that daily task's queue (/en/cities/sydney/ it already requested on 17 Azar). This chat runs no more indexing jobs.
3. In 3–4 weeks: compare impressions and clicks of the city and country pages in Search Console with the weeks before the rewrite.
4. Refresh the `snapshot-iranian` branch from live (it is from 18 Nov and lacks newer therapists), so later local tests match the site.
   **14 Azar 1405:** not done. The workspace cannot reach the live site (proxy 403) and this session had no push access to the repo, so a fresh copy can't get from the server into the branch. Not urgent: the Malmö fix below was tested on the old snapshot and matched byte for byte.
5. Keep city pages in step when facts change: new therapists who see clients in English, new local crisis lines, rule changes cited on a page (each page lists its sources).
   **Audit 14 Azar 1405:** every dated claim on the 69 FA/EN page pairs was extracted from the sources and the time-bound ones re-checked:
   - Stale, fixed: Malmö FA said Sweden's last border-control extension ran to 20 Aban 1405 (11 Nov 2026). The government's November 2026 decision keeps
     checks to 11 May 2027 (21 Ordibehesht 1406). New sentence + source `regeringen.se/pressmeddelanden/2026/11/aterinford-granskontroll-vid-inre-grans/`
     (SE_BORDER in `nord_common.py`). Source change is local commit "cities: Malmö FA border sentence" (patch file sent to the user; **not pushed**: push was
     refused in that session). Live pages patched by a direct server command, run by the user 14 Azar 1405 (backup /home/mrnazif/backup-malmo-20261205-131340/); only Malmö FA/EN changed. Checked live: new sentence and link present, old ones gone, 5 FAQs, page renders.
   - Still correct: Alberta Time since 1 Nov 2026 (Edmonton); NL 30%→27% from 1 Jan 2027; UK ILR B2 from 26 March 2027; Sweden work-permit renewals at
     90% of the median from 2 Dec 2026; US travel ban unchanged as of late Nov 2026 (Proclamation 10998); USCIS hold vacated June 2026, appeal pending.
   - Dates to re-check: Sweden border checks end 11 May 2027; NL 27% starts 1 Jan 2027; UK B2 starts 26 March 2027; Sweden citizenship language test by Oct 2027.
6. ~~SSL for www~~ **Dropped (14 Azar 1405):** `www.iranian.nikmindclinic.com` has no DNS record (NXDOMAIN at Cloudflare), so no visitor sees a certificate warning; AH01909 is server-side log noise. Cloudflare's free certificate would not cover a two-level subdomain anyway.
7. Optional: a mobile test with PageSpeed Insights for a city page (90%+ of visitors are on mobile; the speed check above was on desktop Chrome).
   **Done 14 Azar 1405 (Istanbul FA, mobile, Lighthouse 13.6):** Performance 93, Accessibility 96, Best Practices 100; FCP 1.2 s, LCP 1.2 s, TBT 90 ms,
   CLS 0.006, Speed Index 1.6 s (all in the green). The first run returned NO_LCP; the second run was clean. No real-user field data yet (too little traffic).
   Possible improvements: hero image is 1408x768 but shown at 662x361 on mobile (~81 KB to save with a smaller srcset version); logo webp 256x256 is 37 KB
   (~36 KB to save); hero cached 1 day only (not uuid-named); low contrast on the primary "رزرو جلسه" buttons; review carousel dots too small to tap.

## Speed check (15 Azar 1405)

The user felt city pages had become slow. Measured on the live site from the user's Chrome (Iran): server TTFB about 0.2 s for every page, city pages no different
from home or therapists; Istanbul FCP 0.70 s, full load 1.95 s; cities hub FCP 0.52 s; longest main-thread task about 0.12 s; HTML gzipped (Istanbul 90 KB on the wire);
images lazy-load (hub: 10 of 137 on load). On the server: load average 0.02, 1.4 GB memory available, disk 42%, self-response 0.05 s. Conclusion: no speed problem;
the first visit from Iran spends about 1 s on DNS + connection to the German server (network, not the site).

Fixed the same day: static files had no Cache-Control. Added a marked block `# BEGIN nikmind-cache` ... `# END nikmind-cache` to
`/home/mrnazif/domains/iranian.nikmindclinic.com/public_html/.htaccess` (backup `/home/mrnazif/htaccess-backup-<date>`): uuid-named files in /assets/ and all .woff2
cached 1 year (immutable), other images, js and css 1 day, no gzip on webp/woff2/jpg/png, woff2 served as font/woff2. HTML stays `no-cache`. Verified live:
moving from Istanbul to Dubai, 4 of 6 site files came from the browser cache, FCP 0.54 s, load 0.68 s. Re-running the block replaces the marked section, so it is safe to repeat.

## Added outside the eight groups (16 Azar 1405, Afghan-page plan)

- **Sacramento** (`/cities/sacramento/`, `/en/cities/sacramento/`) was built on the server from the live Seattle page by
  `afghan-sacramento.py` (not by `cities-pages.py`; there is no `us_sacramento.py`). Sacramento is linked from every US city's
  "other cities" list (live, and now in `US_FA`/`US_EN`), from the USA country page and from the city hub. If a US group is ever
  re-run, the lists keep it; the Sacramento page itself is not touched by any group.
- **"For Afghans in [city]" sections** (`<section id="city-afghan">`, styles in `<style id="af-city-css">`) sit right before
  `#testimonials` on 15 city pages (Melbourne, Adelaide, Sydney, Hamburg, Frankfurt, Berlin, Vienna, Toronto, Washington DC,
  San Francisco, Calgary, Munich, Cologne, Stockholm, London, FA + EN), and a one-line link `<p class="af-country">` closes the
  rules/provinces section of 8 country pages (Australia, Germany, Austria, Canada, USA, UK, Sweden, Netherlands).
  `cities-pages.py` only replaces `#city … #how`, so a re-run keeps the city sections; a country page re-run would drop the
  `af-country` line, so re-add it afterwards (plan doc: https://claude.ai/artifact/LWCpFZeJedNYN4NKAsNVV1).
