# Curator — notes

The curator seat's working state, rewritten to the present before a reset (`docs/seats/CURATOR.md`).

## State (2026-12-28, 08:10Z): paused until Friday evening 2027-01-01 on the maintainer's word; then the lead's split of the new focus

**RM12 (issue 10) is done** and accepted by the lead (655651949), no tier moved. Tier A: rows 46, 57, 81, 93 brought
level with their quotes (0bbabb5). Tier B: three Zenin P cells to the printed value, rows 37, 65, 74 (b3dfa93). The five
effector genes: GTEx v8's records quoted in `corpus/db-gtex-v8.md`, a sentence and cites in rows 3, 93, 115, 132, 153
(3aea4af). Not done, and said: whether each quoted sentence supports the row's wording; the full quote check (the
runner's, on request).

**The lead's twelve P values against the GWAS Catalog (655649736) are done** (my reply 655652371): all twelve are
printed for the analysis the line describes; row 105 gained Lu 2018's combined line as a quote (de6dc07). The module
seat builds **3.1.0** from the rows as they stand (the lead, 655651949); the scout's paper is not part of that build.

**Li 2026 (pmid-43186078) is read, 7abff65** (2026-12-28, 04:10Z; reported 655658377): the note, a multivariate
study line at rows 4 (by its proxy), 20, 27 and 167, a closing paragraph at rows 14, 39, 59, 162, 29, 88 and 15, and
the leads' positions and r² in `corpus/db-ensembl-116.md` (q1413 to q1432). No tier or cell moved; the export gains
four study lines, told to the module seat (3.1.0's base predates them). The scout closes its own queue line.

**In hand, in this order** (rows/PROGRESS.md, "In hand"):
1. Four candidate rows from 178 on, Li's leads over 1 Mb from every row: rs12406721 (1p13.3, GRCh38 1:107,020,621),
   rs2107595 (7p21.1, 7:19,009,765), rs1689406 (12q21.33, 12:89,360,949), rs7258722 (19p13.11, 19:18,698,105). Each is
   read first in the inputs' own deposits (Timmers, Deelen, Zenin, Park, then Pilling, FinnGen, Foote, Open Targets),
   tier by D16 as row 2 was; told to the lead as the plan, not asked. None started.
2. The three leads in weak LD with a row's lead (29 at r² 0.72, 88 at 0.34, 15 at 0.13): a second-signal question
   each (D39.14), conditioned as rows 162 to 169 were.
3. Li's supplementary workbook (Data S2, Supplementary Table 6: the other 27 leads, the per-input figures of each
   lead): `uv run loci fetch-supp pmid-43186078 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13869239/supplementaryFiles'`
   answered 500, then IncompleteRead (a traceback, not an exit 3: a tool fault to tell the lead), then ran for
   minutes; PMC's /bin/ link serves an HTML page and Wiley's answers 403. Retry; when it lands, add a
   `## Reading <day>, supplement` below the note's reading and move its `depth`.

**Paused until Friday evening, 2027-01-01** (two posts in #longevity-loci > general chat, 655669785 and 655669871,
read 2026-12-28 about 08:10Z; `read` shows no sender, taken as the maintainer's by their wording and place): "Can you
cool down until Friday evening to burn less quota?" and "Just release whatever you have and pause on going through new
papers". So this seat does nothing until then but answer what is asked of it: no new paper, no row, and the default
below (prevalence, odds, risk ages) does not start either. Everything of mine is pushed; releasing is the module
seat's and the lead's. Cached since and unread: Li's supplementary workbook (`supp-supplementaryFiles.zip`), Park's
GCST90551884 and GCST90551885 for the four leads (`rows-00065b73`); GCST90551886 failed four times (IncompleteRead).

**05:20Z, the maintainer redirected the work** (Anton, DM 655667588, answered there): stop extending existing
modules; the lead, the scout and the curator prepare disease prevalence, the variants' odds ratios and the risk
timeline (for the chart in the cohort report and the paper), then the cats and dogs reports; not all modules in
parallel, for the quota. Rows 178 to 181 and items 2 and 3 above are parked, none started; their look-ups stay cached
(Park's three deposits and the supplement were being retried in the background). My part comes from the lead's split;
my stated default: for the disease-linked variants the rows hold, prevalence, odds ratio and ages of risk, each with
its source. The decision's ledger entry is the lead's (the message was addressed to it).

**04:35Z, held on quota** (the weekly window at 96 %, over the priming's 95 % stop; `watchdog.sh wait-quota` pulled).
What is cached for rows 178 to 181 and unread: Ensembl `var-`, `popgeno-` and `vep-mane-<rsid>.json`; gnomAD
`genotypes-<chr-pos-ref-alt>.json`; Open Targets `variant-<chr_pos_ref_alt>.json` (43, 226, 48 and 98 credible sets);
the GWAS Catalog's `assoc-<rsid>.json`; and one filtered stream per deposit holding all four leads (Timmers
`rows-5c3f45ed`, Deelen's two `rows-79840401`, Zenin `rows-142abe19`; Park's three, Pilling's four and FinnGen were
still streaming, see the newest `rows-*` sidecars). Not yet fetched: each lead's 1 Mb window in Timmers (D30.18),
Foote's deposits. The supplement's "refused: suffix-less file" is cured by `--name supplementaryFiles.zip`; a retry
was queued behind the deposits. Two fetches at once through the proxy made both crawl: run them one at a time.

**Carried from this session:**
- Scratch helpers are gone with the session; the patterns: a study line beside its quote (row's `note`#`quote` looked up
  in `corpus/<note>.md`, `> [qN] text`), and a number-in-quote comparison that also accepts `× 10−N`, ln, exp, ×2, ×10.
- A sheet that prints a one-sided P keeps it in `p_value` (D26.13); a derived one-sided P goes in `p_one_sided`.
- GTEx's API: `gtexportal.org/api/v2/dataset/variant?snpId=RS&datasetId=gtex_v8` gives the variant id, then
  `association/singleTissueEqtl?variantId=ID&datasetId=gtex_v8` through `loci fetch-supp db-gtex-v8 URL --name
  eqtl-RS.json`. It returns significant pairs only: an absent gene is an absence of a signal, not a test.
- Seven rows name a host gene in `gene` at E3 or E4 (105, 115, 129, 145, 163, 167, 169), by D39.13's precedent at 129;
  not a defect, told to the lead at 115 only.
- The kit pin moved to v0.8.25 (the liaison, 2026-12-28); the session runs it since the /clear of 03:37Z.
- Li's quotes were pulled by a scratch script: a regex per quote with every space read as any Unicode space, each
  asserted to match once (Europe PMC's text carries thin spaces and U+2010 hyphens); a table row is quoted with its tabs.
Standing rules since 2026-12-21: posts readable on a phone; a source with no licence stated is used as open source.

## State (2026-12-14, 13Z; the times in the blocks below were written from a clock an hour or more ahead)

**Issue 10 (https://github.com/dna-seq/longevity-loci/issues/10), points 1, 2 and 4: done, and closed by the lead
(649957836). No state moves against 3.0.0; the export differs from 3.0.0's rows in 57 conclusions only. The module
seat builds 3.0.1 on the row 18 commit. Nothing is in hand.** The lead's calls on the two forks: row 103 keeps T/T
(gnomAD is not comparable at a site it flags itself); row 18 is back to C/C (the matching panel is 1000 Genomes'
three Chinese groups, D31.13; the lead corrected its own word naming gnomAD's East Asians). The bullets below were
written before those calls: where they say row 18 moved or a fork waits, this paragraph supersedes them.
- After 3.0.1's second review (the lead's 649963624, not urgent, for the next build): row 103's reason records 1000
  Genomes' own heterozygote deficit (108 against about 187 expected; a394836, export unchanged). The reviewer's two
  "slightly longer" conclusions are row 103's C/T and C/C; both name the measured endpoint, no edit. Reported
  (649964205).
- The rule changed twice while the work ran; its last form is the issue's third comment: the commonest observed
  genotype in the panel matching the study's population, the larger of comparable panels. Nothing reverts to 2.1.0.
- Point 1 (77e3724, 3c9f995): 41 band rows carry both panels' counts in `verdict_reason`'s last paragraph ("Reference
  genotype (issue 10 ..."), cited from the context axis; quotes db-gnomad-4 q31 to q84, db-ensembl-116 q1272 to q1412.
  **Row 18 moved** (C/C to C/T by gnomAD's East Asians). **Row 103 did not**: gnomAD's joint record carries
  `discrepant_frequencies` (q84) and a low call rate, so T/T stays. Rows 159 and 9 keep the heterozygote with both
  panels' shares in the reference text; 116 keeps A/A. Shares in rows 8, 54, 63, 78, 83, 84, 116 follow gnomAD.
- **The forks, my default written in the rows:** row 18, (a) C/T as written, the lead's word, or (b) C/C by 1000
  Genomes' Chinese groups (141 to 124 of 301) and D31.13; I recommended (b). Row 103, (a) T/T as written or (b) C/T
  by the rule's letter; I recommended (a). On the lead's answer: edit the row's states, conclusions and the last
  paragraph of its reason, export against HEAD, tell the module seat.
- Point 2 (f2f060d): 14 rows, the clause replaced by "Being the reference is a choice of comparison, not a finding of
  no effect." Point 4 (bbbf202): rows 23, 114, 133, 143, 144, 153, a closing sentence on what tier A grades.
- Owed, prose only, not exported: the eight flipped rows' earlier sentence in `verdict_reason` ("A/G, the commonest
  genotype (about 46 in 100 ...") still reads as derived from the allele frequency; the new last paragraph supersedes
  it. Row 64 has no 1000 Genomes record and its East Asian counts are unread.
- Tools, outside git in `.git/seats/comparator/`: `cache.sh` (both panels' records for "rsid variant-id" lines),
  `tab2.py` (counts from the cache), `notes.py` (quotes into the two notes, `cites.json`), `rows.py` (the paragraph and
  cites into rows), `concl.py` with `.git/seats/flip.py` (states and conclusions). gnomAD: query by variant id, with
  `homozygote_count`; a `quality-<id>.json` query (`joint{filters}`) before trusting a site in HLA. Ensembl answers
  503 in bursts: retry.

**12Z, the lead's ask 649935413 (three study lines exported with no ancestry code), done.** Row 73's Revelas 2018
line is read from the authors' accepted manuscript (figshare, cached as a supplement file) and coded EUR on three
articles' quotes, with its pooled OR 1.18, counts and direction filled; corpus/pmid-18034366.md (Novelli 2008) is new,
for its ancestry only. Row 8's WHI line (pmid-40674461) and row 73's Zhu 2019 line (pmid-30633899) stay uncoded:
closed access, abstract only, and neither abstract names an ancestry: unknown, not "the paper does not say". Re-read
if a full text opens. Not done, said to the lead: Novelli 2008 as its own study line on row 73 (a null in American
Caucasians; the abstract has no figure for KL-VS alone).

**Since the reset (07:30Z): the scout's sweep of 2026-12-14 is read**, both queue entries, c8cbfbb and the commit after
it: Álvarez Sirvent 2026's published HLA allele paper (corpus/pmid-43119958.md, full text and workbook; rows 159, 38,
135, 130 name it) and Lee 2026's APOE conference abstract (corpus/pmid-43137207.md; row 96 names it). No cell moved and
the export is byte-identical. The queue's Closed lines are the scout's to write; it was told, with two stale "still
open" lines (the Yashin rows are 176 and 177; row 96 cites both APOE preprints). Nothing else is in hand; the block
below stands for the rest.

The block as written at 06:00Z, before the reset:

**In hand: nothing.** Issue 9 (https://github.com/dna-seq/longevity-loci/issues/9), the reviewers' ten points on
Longevity Map 2.1.0's text: every point that was the curator's is on main and reported to the lead. The next version
is **3.0.0** (the lead, 649848091: point 4 moved `state` on 16 genotype rows, which the registry's convention calls
major); the module seat builds it from the rows.
- 1 and 2 (row 96, 332aee5), 9 (row 49, 8a84291), 5's conclusion (row 71, c0584b8), 3 (a78c64d), 4's sentence
  (fb16468) and 4's states (eaee666 to f73aac4: rows 159, 14, 20, 33, 54, 65, 80, 162; the heterozygote, the commonest
  genotype, is the reference, §6.2). The lead read the eight and accepted them (649847936); the PROTECT tokens stay.
  Its caution: in rows 80 and 159 the heterozygote leads by 46 to 41 in 100, in Europeans only, so the reference
  would differ in another ancestry; the conclusions name the ancestry.
- **7, option A, 6132c85 and 2548efa**: every variant's `phenotype` is a plain trait phrase, at most six words, 60
  distinct in `variants.csv` (was 168). Rules they follow, for any new row: no locus, gene or variant words; the trait
  the row's anchor is of; heard only as a trait where the report shows it (under "Finding", once per genotype row,
  after "If assumed:"), so an outcome is "Chance of living to 100", never "Living to 100", and a bare condition is
  paired with the row's outcome ("Heart disease and parents' lifespan"); a population in brackets where the evidence
  is one ancestry's. The vocabulary is the rows' own: `grep -rh 'phenotype:' rows | sort | uniq -c`. The helper that
  did it is outside git, `.git/seats/relabel.py` in this clone.
- **7, option B, waits on the person** (the lead's ask 649848084, in #longevity-loci > human decisions): a result per
  genotype needs a `phenotype` on the genotype in the row format (the lead's: model, export, docs/FORMATS.md), and
  the voice is a conflict of two guides: just-dna-lite's docs/REPORT_VOICE.md (a fragment a person would say, no
  statistic: "Two A: healthier ageing") against just-dna-curation's docs/FORMATS.md, "The report every module
  shares" (Anton, 2026-12-14: "Higher odds: 1 T (OR 1.08/copy)", never "slightly"). When he picks and the lead has
  built the field, the curator writes 513 labels; the 19 marker rows are unscored and must not read as a direction.
  The 6 lifespan APOE pairs export an empty `phenotype` (their card is headed by the pair code); the lead raises it
  with just-dna-lite's lead, not touched here.
- **10, no edit**: "about 7 months" stays; the row's derivation gives ε2/ε4 −0.56 years, 6.7 months (accepted).
- Seen on the way, not asked: 46 rows carry `replication_failed`; whether each reference genotype's conclusion says
  so, as 71's now does, is unchecked. `studies.csv` notes say "scoring beside" and "an unscored look-up"
  (professional layer; told to the lead with point 3).
The method for any such batch: edit, `uv run loci check rows`, export before and after into scratch folders
(`uv run loci export OUT`) and compare the two (never against `module/`, which lags the rows), commit ending
`Seat: longevity-loci/curator`, push, `done: <commit>` to the lead. Read a label or a conclusion where the report
shows it before pushing: the first pass of point 7 passed every check and still read as a prediction.

**Pacing is back on** (D57, 41e01ec; the priming changed in 39e6738): the repository's pace governs, and the 95 %
stop rules are back as the lead's reading of the person's sentence of 2026-11-19.

**Next work:** the scout's queue (the scout had uncommitted edits to `scout/queue.md` at 06:00Z; its watcher wakes
this seat when entries land), a correction from the lead, or B above.

**The decisions backfill is ended** (2026-12-14, 10Z; kit D267, `rules/DECISIONS_BACKFILL.md`). Weeks one and two are
recorded (D47 to D55, 192f05c; D57, 41e01ec). 2026-11-24 to 2026-12-08, the day D267 landed, held no decision given to
this seat: the three sessions' typed prompts were client commands only (`/seats:seat curator`, `/mcp`,
`/reload-plugins`, `/clear`, `/exit`), the rest `[seat wake]` lines; the person's four messages this seat received were
posts to every seat in #agent-chat > general chat, to the desk secretary (the November report's days, 643098483 and
643098781; "Sure, it should", 644747053, whose question is not in this seat's ledger; how an ask for a go is marked,
647894532, already in the person's corrections file); the lead forwarded no words of the person; this seat never filed a
desk question. The mark says so; the line is posted in #longevity-loci > decisions. From 2026-12-08 the base's rule
holds: a decision given to this seat is written into `docs/DECISIONS.md` when it is made, through the lead.

## State (2026-11-30, 23Z), superseded by the block above for what is in hand

**In hand: nothing.** 172 rows (A 15, B 75, C 44, D 38): the 161 seed loci, the second signals (162 to 169) and the
2015 to 2026 backfill's rows (170 to 177). The scout's queue has no open entry, batch eighteen's corrections (D43)
are applied (868ec1e to 2433a4e, then 77a9472), and the module is built from them (9d87300, signature 997b3356,
just-dna-lite #37). `scripts/dashboard.py --left` prints 0. v1's remaining rsIDs wait on D6 (the person's); row 46's
paywalled paper waits on a person to fetch it. Next work comes from the lead (a correction batch) or the scout's
queue. The block below is the state as of 2026-11-16, kept for its rules and waits; its row counts are superseded.

**The decisions backfill (kit D267, `rules/DECISIONS_BACKFILL.md`).** Week one (2026-11-10 to 2026-11-16) is read
and recorded (D47 to D55, the lead's 192f05c); the mark stands past it. Week one's findings and the method:
- Found: the person gave the curator nothing directly that week (two typed prompts, `/seats:seat curator` and
  `resume`; no message from a person in the ledger; no desk question of mine). Every decision on my work was said
  in the lead's session and forwarded: the five-row pilot, compacting after each row, reading as deep as needed, the
  advisor pattern, pacing measures uncommitted, the weekly cap at 80, 90, 95 % and then pacing off, batches of ten.
  None is in `docs/DECISIONS.md`; the priming quotes most of them.
- Done: nine draft entries handed to the lead (2026-12-14T04:57Z), since by D267 the record is the seat's the person
  gave it to, my grant does not name the ledger, and the lead owes the same backfill over the same days; it landed
  them at 05:10Z. The same route for week two: drafts to the lead, with a reply-by.
- Method, since the helpers sit in a scratchpad that a reboot clears: the person's prompts are the transcript's
  `user` records that are no tool result, command, compaction summary or `[seat wake]` line; the received messages
  are `messages-<day>.jsonl` in the machine's agent ledger (`event` received, `seat` curator), cut at about 200
  characters, so the lead's sends are read whole from its transcript's tool calls. The old organisation's messages
  and desk cannot be opened from here: unknown, never counted as empty. I read the week myself instead of starting
  the rule's Opus reader; it was 65 KB.
- Curator sessions on this machine: 44d9cb42 (2026-11-10 to 11-30), 95c8f04c (11-30), c4a1b143 (from 11-30).

## State as of 2026-11-16, 20Z (written whole before the move to genie's organisation)

Transcripts do not move with the seats (the person, via the lead, 640872406); this block is what a new holder needs.

**In hand: nothing.** Every seed locus has a row (161 of 161; 164 rows: 165 to 169 are second signals or folds), the
scout's queue is empty (d8e0a08), and batch seventeen's corrections (D40) are all pushed (a6aa2af to 9abbb89, then
2327574, e1293d8, 1ffba5f). The last `done:` to the lead (640847775) offered two next steps and took the default:
wait for the lead's next item, ask the runner for nothing.

**Waits on whom:**
- The lead: the next correction batch or new rows. The dashboard's open items D3 to D7 (name and version, the
  `ageing_markers` loci's place, the mortality PGS, the legacy layer's depth, the ancestry-specific loci) are the
  person's and the lead's; no row moves on them until decided.
- The runner: a full quote check, on request only, as an ll- job at a named commit (ask in #longevity-loci >
  curation). The last full run found 6,531 located and 1 no_text (db-gwascatalog-2025.01.09): exit 4, "not all
  checked", never a pass.
- Open, not mine: row 165's mothers' D21 flag rests on Wright's printed 0.031 (pmid-31484785 q181); 165 goes to A
  only once a quoted figure clears it. Pisanu 2026 (corpus/pmid-42928374.md): FURIN's shared variant is unknown,
  the supplementary tables answered 403; re-fetch if they open.
- The org move: do not run the switch until the lead says the person gave the go. A ticket from genie's
  secretary reached this seat (640873650) and sits in the ledger, unused.

**Routine per row** (unchanged): look-ups; the note and the row in one commit (`git commit -q -F - --only -- paths`,
`git add` first for a new file, message ending "Seat: curator" and the Co-Authored-By line);
`uv run loci check quotes --since <the row's parent> -q`; a literature search on the rsID (every PMID from
literature_search, title-checked); self-review; a lessons entry in the log below, above the previous one; a line in
rows/PROGRESS.md; push; `done:` to the lead with each question carrying options and a default.

**Rules to carry** (the full list lives in docs/DECISIONS.md; these are the ones the last batches turned on):
- D39.18: in each study the stronger line is read at its marginal and the weaker conditioned on it, never both.
- D40.3: two lines whose z differ by less than one SE of their difference rank neither; the seed row keeps its
  marginal, the second signal is read conditioned.
- D40.1: a healthspan anchor needs a co-occurring lifespan study that is the locus's own (§4.5, D16, D17.1, D30.2).
- D30.18: stepwise joint conditioning over the 1 Mb window on every lifespan line stronger than the lead.
- D29.18, D30.1: Wright's Table 8 filtered on its own arm; a Table 9 AncestryDNA line counts only if the table holds
  it with the AncestryDNA z set to 0.
- D39.9: a live read moves nothing until it is cached and quoted.
- Conditional z: z_c = (z1 − r·z2)/√(1−r²), r on the healthier alleles from 1000 Genomes' phased EUR haplotypes
  (population line db-ensembl-116 q1174); the joint version by the matrix inverse. Always "derived".
- An `unharmonised` warning where the effect allele is the risk allele is accepted (row 66); PROTECT:ABSENCE_OF_RISK
  as row 66 carries it.
- Never re-fetch a fixed-name cache file a note quotes; never write the cache's path in the repo.

**Latest quote ids** (the next one is +1): db-ensembl-116 q1212, db-opentargets-26.09 q1570, pmid-29227965 q302,
pmid-30642433 q428, pmid-40759756 q226, pmid-30729179 q194, pmid-31413261 q374, pmid-40021682 q234,
db-finngen-r11 q134, pmid-37550455 q88, pmid-42928374 q3,
doi-10.64898_2026.08.24.26361177 q4.

**What is lost with the session.** The helpers lived in the session's scratchpad, outside git: a note-appender
(one quote line per call: key, depth, the cached file and a regex for the line, the prose with q-numbers), a phase
script (r and haplotype counts between two rsIDs from Ensembl's 1000 Genomes genotypes), and fetchers for a
variant's Ensembl records and a locus's deposits (Pilling, Timmers, Zenin, Deelen, Park, FinnGen, Foote, Open
Targets). A new holder rebuilds them from the notes' own lines: every quote names its cached file and line, so
the pattern is in corpus/. Open Targets' set size: ask `credibleSet(studyLocusId){locus(page:{index:0,size:1}){count}}`,
since a page of `locus` rows is truncated. Ensembl LD: `/ld/human/RS/1000GENOMES:phase_3:EUR?window_size=500;r2=0.01`
(500 kb at most). Run the interpreter as `uv run python -I`.

**Learned, in short:** quote ids are read from the note, never assumed; a `trait_efo_id` is read off the Catalog
record, never left empty; multi-line text edits want whitespace-tolerant matches; a full quote check takes about
70 min and belongs to the runner; this repo has no tooling seat, so tooling wishes go to the lead.

## Log (from 2026-11-10)
- 2026-12-14, the sweep's two queue entries (rows 159, 38, 135, 130 and 96, prose only): a paper's table can misprint a P its own FDR column contradicts (Table 1's 0.001 beside FDR 0.097; the workbook's 0.0098 fits), so read the workbook's line. Europe PMC's flattened text carries thin spaces around "=" and a non-ASCII hyphen in "whole‐genome": pull a quote with a pattern loose at those places, never by typing it; a quote from the title block of a conference abstract was not located by the check though the words are in the cache (cause not looked into; a body sentence was quoted instead). Springer's supplements answer at static-content.springer.com/esm/art%3A<doi, / as %2F>/MediaObjects/<file name> when `list_supplementary` gives names with no URL. Verify a note key before citing it from memory of a row's prose: Bae 2022 is pmid-36613555, and 33948810 is Gurinovich 2021 (the advisor caught it after the push; fixed in the next commit). A claim repeated in a row needs its own quote, not the neighbouring one (coeliac disease, q22 added). The scout's files were uncommitted when the work began and committed by the time of the pull: check `git status` again before the commit.
- 2026-12-14, issue 9 points 3 and 4: a count taken with `grep -c` is a count of lines, and two of 57 endings folded across a line; count matches of a whitespace-tolerant pattern. A reviewer's wording complaint can be a state error underneath: "two copies of the less common version ... It is the reference" was §6.2 broken in eight scored rows, found only by listing every variant's neutral genotype against its own frequencies. `module/` lags the rows, so an export is compared with an export of HEAD, never with `module/`. A live gnomAD read (the plugin's `lookup_variant`, `frequencies=true`) may confirm a row's own figures but moves nothing uncached (D39.9).
- 2026-12-14, row 96's text brought level with the published Longevity Map 2.1.0 (issue 9, points 1 and 2): a target given as a file is met by exporting to a scratch folder and `cmp`, before the commit, and the other exported tables are compared with `module/` to show nothing else moved. A phrase that straddles a folded line wants a whitespace-tolerant pattern with its count asserted (5, 6, 1 here). Read the registry before repeating an issue's premise: the issue says no APOE module is published for a reader to open, and the prod catalog holds antonkulaga/apoe_epsilon 1.1.3; the edit stands either way (it is what users have), and the difference went to the lead. Commits end `Seat: longevity-loci/curator` since kit v0.1.378. Points 3, 4, 5, 7, 9 and 10 of the issue are mine for the next version.
- 2026-12-01, Alvarez Sirvent 2026 re-read at full text and supplement (rows 135 and 38, prose only, no cell moves): medRxiv answers 403 to urllib's default client name and 200 to a named one (the lead's c8f40ad; retry the hosts that refused before, Research Square at row 151, when they matter). A journal page fuses reference numbers onto rsIDs and words (rs927515214 is rs9275152 and reference 14): take identifiers and numbers from the workbook. Read the paper's sentence on which group an odds ratio is for before turning it, and write the turned one as derived. A lead SNP's line can disagree with its own frequencies (Hap-Y's rs4335021): compare on the imputed allele's line. Before calling a cohort a sample outside a meta-analysis, read that meta-analysis's cohort list (the 100-plus Study is in Deelen 2019, q377). The scout's queue line is the scout's to close.
- **Batch eighteen's corrections, D43.1 to D43.11** (2026-11-20; 868ec1e to 2433a4e), no tier moves. Lessons: a conditioned read applies to a flag as to a pass (D39.18): 171's flag came off once Wright's fathers were conditioned on 71's line. A flag scaled from an effect the row calls overfit tests the artefact (D31.11 over 41's practice). Say what "overfit" rests on (the reference misfit, a within-cohort sex difference in frequency), and quote the authors' own checks when they passed. Two odds ratios of different contrasts need a printed conversion before D21 runs (73). A mechanism follows the signal's own sets, not its seed's (D30.9). In a scripted edit, strip cites after the targeted replacements, or assert each replacement (171's study tests kept the HG00096 cites). Take a discovery SE from the printed SE, never back it out of a P of another method. Compute heterogeneity with the sign checked against a known value (46's first run flipped it). Every withdrawn claim in a note gets a dated superseding reading, not only the row. A heading's depth must be one of the note format's words ("superseding" is refused).
- **71 ATXN2, Foote's seven factors** (2026-11-20; 28584a1, then the correction), owed since row 171. Factor 6 (disability) is genome-wide at the lead's r² 0.81 proxy rs7137828 (P 2.8e-10); healthspan 0 to +, tier B unchanged (D27.3). Lessons: the position regex was a digit short again (11.2 Mb read for 112 Mb, as at row 87): count nine digits for a position above 100 Mb, and check the fetched range before reading a window as empty. A new genome-wide line at a seed row's proxy reopens every conditioned read of its second-signal row: 171's F6 read conditioned flips T to less frail (EUR P 0.14, CEU 0.010), put to the lead. Say whose allele a sentence means when the proxy's shorter-life allele shares a letter with the lead's longer-life one. A factor's name and the Q filter come from the deposit's own `-meta.yaml` (fetch `GCST…tsv-meta.yaml`), never another row's data line. A genome-wide Foote line gets a study entry (rows 51, 83), or `loci export` never emits the line that fills the cell. Gap bounds in a deposit: fetch a wide window and quote the last line before and the first after.

- 2026-11-20, row 96's two preprints: bioRxiv's API record works as medRxiv's (`api.biorxiv.org/details/biorxiv/<doi>`, `fetch-supp --name biorxiv-details.json`), both CC0 here; the cached file is flattened text, not JSON, so quote from it as printed (`[&ge;]`, `{varepsilon}`). A composite outcome (dementia or death) is not a mortality estimate. The queue's closing line is the scout's to write: tell it the commit.

- 2026-11-20, D42.10's seven no-rows: an old-array hit dropped by its authors' QC is checked against the references first; all seven sat at alleles Europeans do not carry, so the deposits had little to say. Park's deposits keep lines below its own 0.1 % filter: read the frequency before counting a Park line.

- 2026-11-20, row 177 NRDE2: a multi-allelic site has no gnomAD record by rsID ("Multiple variants found"); query by variant id, and take the GRCh38 reference from Ensembl's mapping (here C, not the ancestral G), or the id comes back "not found". A deposit fetch run with a zero position matches by rsID alone: re-run it by both positions before writing "no line". When a service comes back, correct the rows that said it could not be read.

- 2026-11-19, Lunetta 2007 and row 176 ECHS1: a printed P below 5e-8 is not genome-wide when the paper's own call says nothing is (D17.3); read the abstract's conclusion before the table. For an old-array discovery, compare its printed minor allele frequency with gnomAD and 1000 Genomes first: Yashin's 0.20 against 0.05 decided the row before any deposit. Read a supplement's QC section to its end, and Pilling's top-10 % deposit has the opposite sign of the attained-age ones.

- 2026-11-19, row 175 MYO5B: Ensembl's REST service refused (proxy 503) all session. gnomAD's API answers a GraphQL query by GET, so `loci fetch-supp db-gnomad-4 'https://gnomad.broadinstitute.org/api?query=…'` caches the variant record (its populations include 1000 Genomes'); the plugin's `lookup_variant` gives the locus from a local snapshot but is not a cached source. A rare-in-Europe allele should always get its other-ancestry frequencies read: here T is 13 % in Africans, which the genotype texts and the ancestry caveat must carry.

- 2026-11-18, Catalog line rs4709783: read the paper's own P before building. The Catalog prints mantissa and exponent, so 5.3e-8 shows as 5e-8; the supplement settled it as not genome-wide, and the larger scan holding the same people (Pilling 2017) confirmed it gone. A no-row line, as Kashtanova's (PROGRESS).

- **174 SMIM7P1** (2026-11-18), tier B, rows 128 and 149's shape. Lessons: Zenin's last column is −log10 P (the
  row 130 lesson, missed at 171 and 172 and corrected, 717de08): read the header line before every Zenin number. Run
  the literature search before writing its sentence. An African-ancestry discovery whose European look-ups pass at a
  far smaller effect is read as support for the direction, not replication of the effect (put to the lead).

- **173 B3GLCT** (2026-11-18), tier B, row 68's shape. Lessons: a Catalog line with no rsID is a GRCh37 position
  (Pilling's build); find the rsID with GRCh37's `overlap/region` filtered to single-base variants of the paper's
  alleles. A rare variant is missing from Timmers, Deelen, FinnGen, Zenin, Foote and Open Targets: write each as
  untested, and `untested` (unquoted) is the outcome cell's word. The Catalog's "increase" under parental longevity can
  be a Martingale β where positive means shorter: say so in the note.

- **172 SRRM3-POR** (2026-11-18), tier D, row 22's shape. Lessons: a Catalog line can be a genotyped SNP below the
  paper's own call (rs17685 5.7e-7 after genomic control); build the row on the paper's imputed lead (bp75763624 =
  rs28689051 by GRCh37 overlap) and say so. Foote's deposits can print an effect allele whose frequency is the other
  allele's (G 0.345 where G is 0.68): read no direction then. Pilling 2017's supplements come whole through Europe
  PMC's `/{PMCID}/supplementaryFiles` via `fetch-supp` (D42), where PMC's /bin/ links 404.

- **171 MYL2-VHRT** (2026-11-18), the first GWAS Catalog line, row 168's shape. Lessons: a Catalog line near a seed
  is a second-signal question first (D39.14), not row 170's standalone pattern; scan the window between it and the seed
  lead in Pilling and Timmers (`--rows` on positions) before conditioning, so the conditioning set is complete. A
  Catalog line whose digits match the deposit may still come from a supplementary table: write its source as unknown.
  Read Wright's Supplemental Tables 8 and 9 over the window before writing "AncestryDNA unread": the cached tables held
  a proxy (r² 0.92) with a printed heterogeneity P. The panel for conditionals is EUR haplotypes (rows 162-169); CEU is
  named as the low end, and Ensembl's own CEU r² (0.32) differs from the phased CEU r (0.53): say both. No
  `p_one_sided` on a line the row reads conditioned. Pilling 2017's supplements: PMC's /bin/ links answer 404.

- **Backfill row entries (2026-11-18)**: 96, 43, 73, 59, 46, 84, 48 and the TL rows done, one commit each. More
  `check quotes` misses on verbatim text: a quote holding `TNF-α`, one running into a word fused to the next sentence
  (`mortality.ConclusionShort`, `ResultsMultivariate`); cut the quote short of them. Pre-check every quote with a
  whitespace-normalised `index` before writing the note (the nb43q/nb96q pattern).
- **96 APOE backfill (2026-11-18)**: ten notes at abstract depth (Rasmussen at full text), named in the row's prose.
  Lesson: `check quotes` fails a quote holding bracketed text such as `rs429358 [APOE]` even when it is verbatim
  (Shadyab 2017's abstract); quote around the brackets. To the lead as a tooling note.
- **170 CYP26A1-MYOF (2026-11-18)**, the first row outside the seed (next free id, D39.14). Lessons: `check rows`
  bands a study's `stat_significance` by its printed P, so a P read as sub-genome-wide on design grounds (best of six
  thresholds) stays `significant` in the study and the tier argues it in prose; `p_one_sided` is capped at 0.5, so a
  replication the other way carries no one-sided P. D21's calibration for a scan with no rs429358: its own APOE tag
  (rs769449, log OR from the printed case and control frequencies) against Timmers' line at the same tag. Deelen 2019
  pools LLFS and HRS (its control-definition sentence names both). Foote's deposits held no line by rsID or GRCh37
  position here, unproven absent. PMC's article page through `fetch-supp --name pmc-article.html` works when Europe
  PMC's full text answers 500 and PMC's BioC 429.
- **Alvarez Sirvent 2026 (2026-11-17)**, the scout's HLA-II preprint, note doi-10.64898_2026.08.24.26361177 at abstract
  depth; rows 135 and 38 unmoved (Hap-Y's longevity result and every tag unknown). Lessons: medRxiv answers 403 to
  every page, PDF and JATS fetch from here, and Europe PMC's preprint full text (PPR1306907) answered 500; `loci fetch
  PPR…` says `unreachable`. The medRxiv API record (`api.biorxiv.org/details/medrxiv/<doi>`, `fetch-supp --name
  …json`) carries the abstract and the licence, quotable at heading `supplement`. Europe PMC's search by `DOI:` gives
  the PPR id. Re-read when a full text opens or a published version appears.
- **After each row: `uv run loci check quotes --since <the row's parent> -q`** (d63682d), in place of the scratchpad
  subset script. First run, since 7d34929 (every note touched today): located 4,765, exit 0, about 12 minutes.
- **Full quote checks go to the runner** (its offer, 640823502): ask in #longevity-loci > curation with the commit;
  it runs `loci check quotes` as an ll- job and logs the result in runs/LOG.md. A full run takes about 70 minutes.
- **Batch seventeen's corrections (D40): done 2026-11-16** (a6aa2af to 9abbb89). Next: whatever the lead queues; the
  module seat rebuilds after the `done:`.
- **Batch fourteen's corrections (D37): done 2026-11-16** (d261b34 to 98d2df0; `done:` to the lead). Owed at next
  touch: 97's healthspan on D37.4 (done, 0 kept, 5bf56e6); the 107-family Kolbe rows' P values as Fisher's exact (D37.1; done, 2aaf985).
- **Markers under way:** 23, 30, 105, 106, 112, 114, 128, 132, 133, 141, 143, 144, 145, 149, 153, 160, 161, 115 and 129 (142 folded in) committed (D38 applied; 117 back to D, d70545d, D39.6) (the pattern; check rows exempts ageing_markers rows,
  cee1271; scratchpad fmk.sh RSID CHR POS37 POS38 OTID OTID2 and pre.sh RSID fetch a marker's look-ups). 141, 143, 144, 145, 149, 153, 160, 161, 115 and 129 done. Markers finished.
  Next: the owed corrections (97 done, Kolbe P values done, D34.1 sweep done with no flag moving; 62 done, D kept; 103 done, C kept (question 38-sharing open); 48/49/72 done; 35 done (flag unknown); 63 mech:diabetes done; the "63/66 cites" item could not be traced to a decision, asked of the lead). Batch sixteen (D39.7 to D39.13) done 2026-11-16, both handoffs; 145's proxy healthspan left untested (no proxy quoted).
- **Markers (D32, D36.3), from 2026-11-16:** every scored seed locus has a row. Left: 23 TERC (fold 104, r² 1.00 CEU),
  30 TERT, 105, 106, 112, 114, 128, 132, 133, 141, 143, 144, 145, 149, 153, 160, 161, then 115, 129, 142 (brain age).
  Plan for a marker row (the first sets the pattern; say it to the lead with 23): mechanism `ageing_markers`; tier by
  the marker's own GWAS evidence under §4.1 (the marker's phenotype in place of lifespan); every genotype `neutral`,
  each conclusion a tendency in the marker, no good or bad colour; the variant's `trait_efo_id` the marker's, read off
  the GWAS Catalog record, never typed; outcome cells from the usual lifespan look-ups. TERT's ids are separate
  signals: Li 2020 (pmid-32109421, Table 1) marks rs2853677 a conditionally independent second TERT signal beside
  rs7705526; r² among 30/132/133/153 is 0.21 to 0.49 in CEU, so no D14 fold there (check 30 against Li's leads).
  Papers fetched (all title-checked): Li 2020 LTL 32109421, McCartney 2021 clocks 34187551, Gupta 2023 mtDNA-CN
  37587338, Lin 2022 Taiwan clocks 34962275 (abstract only), Lu 2018 IEAA/TERT 29374233, Wright 2017 LOY 28346444.
  23's look-ups are cached (f23.sh pattern): rs10936599 a missense, GRCh38 3:169,774,313, GRCh37 3:169,492,101, C
  0.755 NFE; Li's line is at rs10936600 (T −0.086 SD per T, P 7.2e-51); Timmers T +0.0085 P 0.057, Zenin T −0.0167
  P 0.0032 (T the longer healthspan), Deelen, Park, FinnGen flat; Catalog 21 associations, OT 252 sets, unread.

- **Done 2026-11-13:** the lead's batch-eight read (69 6e84ae7, 73 3bd0035, 74 29a4eee, 72 6cbf8f6, 65 eaecd72) and the D29.18 sweep (rows 6, 8, 15, 21, 29, 39, 93 name a Table 9 line that no longer counts; no tier, token or cell moves; 69 moved its prose in 6e84ae7). Next: locus 76.
- First locus done by hand: 46 LPA, tier A kept (060c9bd). Shown to the lead in `#longevity-loci > formats`
  (639271230) with six format questions: a cite for a database release (Open Targets, gnomAD), nominal replication
  read as `not_significant`, no design for "cases aged 90+", file names for seed loci whose names hold `/`,
  spaces or nothing (81, 103, ~30 more), duplicate seed loci (IL6R 8/157, HTT 25/158, TERT 132/133/153), and
  whether rows get a changelog line. None blocks the plain loci; 81 and 103 wait on the file-name answer.
- The lead's format answers landed (e466070, 06423f1, a970b44) and 46-LPA moved onto them (04cc507): a db note
  for Open Targets 26.09, Deelen's column nominal. Waiting on the person, through the lead: whether a replication
  look-up with P and direction but no effect size may support (§6.3); until then CHARGE-EU 90+ stays
  not_significant with the reason in its statistical_test. Also with the person: the duplicate seed loci
  (8/157, 25/158, 132/133/153), skipped until answered. Rows get no changelog line.
- The compaction test ran (2026-11-11, 23:28Z): the session came back holding the seat and knowing the pilot;
  nothing woke it afterwards, so the lead wakes it after each row until kit #409 lands. Reported as 639308908.
- **Ten-row run** (the person via the lead, 639308791 and 639308811), from 6 CELSR2. Per row: commit, `done: <row>;
  compacting` to the lead, `watchdog.sh compact`, end the turn; the lead wakes the next. Stop at 95 % of the 7-day
  window or 95 % of the 5-hour window. After each tenth `done:`, re-measure the pacing and
  go on with the next ten, unless blocked or steered (the person, 2026-11-11, via the lead, 639316091: "After 10
  adjust pacing and go next 10 and so on unless blocked or I steer"; this replaces the earlier pause after ten). Rows done in this run: 6 CELSR2 (1 of 10), 38 HLA-DQA1 (2 of 10), 81 FES/FURIN (3 of 10), 103 (4 of 10), 2 PABPC4 (5 of 10), 4 LINC02796 (6 of 10), 5 FPGT / TNNI3K (7 of 10), 7 MAGI3 (8 of 10), 8 IL6R Asp358Ala with 157 (9 of 10); 10 RABGAP1L (10 of 10); second run: 11 LINC01875 (1 of 10), 12 KCNK3 (2 of 10), 13 PRKD3 (3 of 10), 14 LINC01122 (4 of 10), 15 AFF3 (5 of 10), 16 LRP1B (6 of 10), 17 CASP8 (7 of 10), 18 TMEM43 (8 of 10), 19 HMGB3P12 (9 of 10), 20 RNU1-96P (10 of 10); third run: 21 IP6K1 (1 of 10; held, then committed under D20), 24 NLGN1 (2 of 10), 25 HTT with 158 (3 of 10, after the colocalisation sweep), 26 GPR78 (4 of 10), 27 LINC02513 (5 of 10), 28 RNU1-63P (6 of 10), 29 MAML3 (7 of 10), the Timmers 2022 survival sweep (a correction, not counted), 30 TERT held on D4, 31 LINC02064 (8 of 10), 32 intergenic 5q14 (9 of 10), then the lead's review of 103, 8, 2, 10 with 5, 4 and 11 under D17/D18 (one commit each, not counted as rows); 6's healthspan re-cited to Zenin's cached file (597d9fb); 103 re-tiered B under D16 (5abae88); the Open Targets quotes re-quoted from cached records (f69c8d8); the corrections of 71 (d44fd4a) and 67 (3dd792c) done, the E3 gene rule at 57 (8d27300) and 80 (728d78d), 67's MANOVA study added under D15 (a519ae4); 38 corrected again at 103 (the AncestryDNA tag is shared); next 96 APOE waits on D2, so the seed tier B by locus_id.
- **10 RABGAP1L** (2026-11-11), tier C re-tiered (seed B); briefly blocked on a `study_design` value, which the lead
  added as `current_age_quantitative` (8187cb8; the study written as a row, not prose). Both seed rsIDs
  (rs10798302 lead, rs16847402; r² 0.53, D′ 0.99, cached as db-ensembl-116 `ld-rs10798302-rs16847402.json`) come
  from Wright 2019's S8 `Male_Female.AGE`: a quantitative GWAS of AncestryDNA customers' own current age (n 482,068,
  λ 1.374, LDSC intercept 1.04, S Table 3), not the parental meta-analysis the seed names; neither is in S9. Raw P
  1.7e-8 (the catalog's 2e-8, GCST009448), genomic control 1.5e-6; the paper names only APOE and MAP2K6 from it.
  Class VIABILITY_AF (§4.5, confirmation only), so tier C either way; the AncestryDNA fathers 1886-1940 result (G,
  raw P 7.5e-4) is the same customers, not a replication; Timmers sumstats P 0.19 same side, Zenin null. Wright's G
  at rs16847402 (Ensembl T/C) is the forward C, by complement (derived). Open Targets 26.09: count 0 for both in
  the seven lifespan studies plus GCST009448 (whose three sets are 11p11, 8p12 WRN, APOE): C4, no gene. Cached,
  quoted. Rules settled: a current-age GWAS is VIABILITY_AF / current_age_quantitative, confirmation only, so never A/B
  alone; Wright's S8 keeps the raw P as the study's P, the genomic-control P beside it in statistical_test; the
  AncestryDNA parental result is not a replication of the same customers' age GWAS; mechanism with membership-only
  records (no allele) is general_ageing with the traits named, never a direction; the seed's second SNP at r² 0.53 is
  named in the header and verdict, not scored.
- **38 HLA-DQA1** (2026-11-11), tier B (seed A), advisor-checked. Lead rs34967069 (Timmers 2019 Table 1, q16). Rules
  settled: in a multi-signal region (MHC), a seed rsID with no quoted r² to the lead is named in the verdict, never a
  `proxy_rsid` (frequency bounds on r² move with the frequency source and are not written as findings); Joshi's
  rs34831921 and Pilling's rs28383322 stay unscored. Open Targets 26.09 resolves neither rsID and has no lifespan set
  in the MHC: C4/E4, no flag (nothing to cite), `gene: ""`. Timmers 2019's Figure 4 source data is cached
  (`fetch-supp`, q17): its R2 column repeats Freq1 and its rsID/Proxy headers are swapped, so no r² is read from it.
  Wright's S8/S9 hold clumped "representative" SNPs only: a lead's absence there is not a null. Age MIDLIFE INFERRED
  (Joshi q9, at his SNP). Seed trade-off (hypothesised) not recorded.
- **103** (2026-11-11), tier B re-tiered (seed A); first written C, moved to B the same day under D16 (the lead,
  639325686). Healthspan genome-wide (Zenin, P 1.4e-11, its own signal: LD shadow from 38's lead 2.9 vs z 6.9),
  not replicated (P 0.146 in unrelated UK Biobank others). D16: a co-occurring lifespan signal is a scoring-class
  lifespan study at p < 0.05, same allele and direction; Timmers 1.4e-4 (summary statistics, pmid-30642433#q23)
  is one, so healthspan scores and the single-study clause gives B. AncestryDNA mothers 3.3e-4 at rs3135006, r²
  0.80 to rs1049053 (Ensembl 116, cached by RM3: `corpus/db-ensembl-116.md`). Both lifespan results are shared
  with 38 (r² 0.32 between the leads; shadow 3.3 vs z 3.8) and unconditioned: kept as a caveat in the verdict.
  D16 also: no HEALTHSPAN_ONLY token (C keeps a locus out of scoring); a C row keeps directional genotype states
  (only R-TIER-1 forces neutral). It decides 35 IRF4, 66 TYR, 86 DEF8 and the mvAge-only loci (2 PABPC4 the
  first: C, its lifespan P 0.071). Phase from frequencies plus r² is written as derived, never as a record.
  Mechanism general_ageing from Zenin's multimorbidity line (q11).
- **8 IL6R Asp358Ala** (2026-11-11), tier C re-tiered (seed B), 157 folded in (D14: rs8192284 merged into
  rs2228145, db-ensembl-116#q7-q8; the file `8-IL6R_Asp358Ala.yaml`, `also_loci: [157]`). Nothing genome-wide at the
  variant; R-TIER-4 keeps Rosa 2019's cis-MR (34 instruments, none the variant) out of A/B: annotation, linked to C
  through the catalog's sIL6R record (derived). Nominal and one-sided: Timmers sumstats 0.0034, Wright AncestryDNA
  fathers 0.0011 (raw P, as at 38/103; mothers 0.0051) at rs7518199 (r² 0.93, phase by frequency), Zenin 0.017; WHI
  survival to 90 null (OR 1.00 CC vs AA, abstract), too wide to contradict, so C not D. C here is a judgement, no C
  clause fitting the lead literally (not suggestive; the replication is independent, not same-group). WHI's survival
  to 90 (52 % reached it) is OWN_SURVIVAL, not EXTREME_SURVIVAL_CC (§4.5: ≥90th/99th percentile, centenarians), so
  exceptional survival stays untested. Wright S9's columns are meta P, n, AncestryDNA P, β, SE, UK Biobank P, β, SE
  (misread once at this row, fixed in the follow-up). Rules settled: the first coding lead is effector E1 with `gene` named
  (§4.2's coding clause, Ensembl's and Open Targets' missense consequence); causal level read from longevity sets
  only, and a cached `credibleSets(studyIds, variantIds)` count 0 is the citable C4 (the filter matches members, not
  only leads, checked at MAGI3); a trade-off read from stated catalog alleles is `tradeoff` with `negatives`;
  drug-target loci get `mr:drug_target_proxy` and genotype text that names no treatment (R-VOICE-4). Pilling's
  rs6689306 (suggestive, r² 0.40, A with A by D′) named, not scored. For the lead: §5.2's example "IL6R rs2228145
  (B)" conflicts with R-TIER-4, and R-RARE-2's "never above tier B" with R-TIER-4's "never A/B" (PCSK9 R46L); and
  whether R-CAUSAL's "marks a region" unless C1 lets a C4 coding lead's text say what the variant does to the protein
  (here "dampens interleukin-6", quoted at pmid-39579785#q1): kept, asked.
- **7 MAGI3** (2026-11-11), tier B kept, advisor-checked. Lead rs1230666 (Timmers 2019 Table 1, q29; P 6.4e-9, new
  there, so no LifeGen-only result: the sumstats' "--" is direction only). Rules settled: C level by §4.2's PIP
  threshold even from a PICS set (0.64 in the lifespan set, C1), with the method and the in-set coding candidates
  (rs2476601, rs6679677 at r² 0.67, PIP 0.02) said in the verdict, and C1 never turning the genotype text from
  "region" to a gene; whether §4.2 should treat LD-only PICS as SuSiE is a question for the lead (not blocking).
  Timmers 2020's GCST011100 association has no effect size in any cached source: prose, not a directed study (D15).
  The GWAS Catalog's disease records are cited through the catalog note only (their PMIDs are not
  literature_search results); every stated allele read before a trade-off is judged; one with a self-contradicting or missing allele leaves it open ("none detected", never "none"). Age UNKNOWN:
  Timmers 2019's age-band section names only APOE, CHRNA3/5, CDKN2B-AS1 and ABO.
- **5 FPGT / TNNI3K** (2026-11-11), tier B kept, advisor-checked. Lead rs146254978 (Pilling 2017 Table 2, q15),
  genome-wide only in the parents' age-at-death analysis (n 208,118, P 4.6e-8; attained age 0.021). Rules settled:
  Pilling's age-at-death β is on summed z-scored ages (q17), positive = longer life, the opposite of the Martingale
  sign the note's header gives; calibrated at BEND3 rs1627804 against Timmers (q18, pmid-30642433#q28), never from
  the GWAS Catalog's reading of the same table. A variant Open Targets does not know is C4/E4 with no flag and
  `gene: ""`; its mechanism `general_ageing` is written as unassessed, never inferred from a gene's name; pleiotropy
  left empty (unsupported) rather than `broad`. A top-10 % P with no direction is not an outcome cell: exceptional
  survival `untested` (Pilling's workbooks: PMC serves HTML to a script). The study P is the paper's 4.6E-08, not
  the catalog's rounded 5e-8. New database note `db-gwascatalog-2026.10.29` (REST API v2, `associations?rs_id=`,
  release from `/api/v2/metadata`); the old `2025.01.09` note no longer has a citing row.
- **2 PABPC4** (2026-11-11), tier C re-tiered (seed B) (B since the D25.13 sweep), the first mvAge-only locus. Rosoff 2023 Table 1: rs3768321
  G +0.0079, P 6.46e-10, novel (no input GWAS genome-wide within 1 Mb), Q P 0.02. Lifespan: Timmers sumstats P 0.071
  (G longer, "--"), not p < 0.05, so D16 gives C; healthspan suggestive (Zenin sumstats 1.8e-7). Wright S8/S9: no
  clumped SNP at it (nearest 135 kb, P ~1e-3, LD not read). Open Targets 26.09 (cached, RM3): mvAge's set
  (GCST90321079) PIP 0.17 C2, L2G PABPC4 0.23 E3, gene ""; the same variant is HDL's (PIP 1.00) and triglycerides'
  (0.90) fine-mapped variant, the anchor for mechanism metabolism. Genotypes: common G/G neutral, T carriers risk
  (C rows keep directional states, D16). Seed-B loci whose seed source is Rosoff alone (4 LINC02796 and others in
  Table 1) go the same way unless a lifespan study reaches p < 0.05.
- **4 LINC02796** (2026-11-11), tier B kept (seed B), the first mvAge-only locus D16 lets score. Rosoff Table 1
  (q8): rs2613508 C +0.0077, P 7.77e-9, Q P 0.60. Lifespan: Timmers sumstats P 5.3e-4, C longer, "--": the
  co-occurring study, so the single-study clause gives B. Healthspan Zenin 3.3e-4, same side. Wright S8/S9 and
  Deelen SD1: nothing within 0.5 Mb. Open Targets 26.09: mvAge set abc062e8… led by rs2613508, PIP 0.048 of 75
  (C3), L2G NEGR1 0.56 (E2), gene NEGR1; BMI set (GCST009001) lead rs1993709 r² 0.99, G with T by frequency
  (derived), so T raises BMI: mechanism metabolism, pleiotropy mech:adiposity + broad. Open Targets ids here are
  REF_ALT as the record has them (1_72367899_C_T), not the seed's guess: a variant query on the wrong order returns
  null.
- **38 corrected** (2026-11-11), the lead's review (handout 20261111T004405Z-review-38) applied; superseded at
  103: B on the single-study clause, the AncestryDNA tag being shared with 103 (r² 0.80 to its lead). Was B for
  §4.1's tag clause: Wright S8 (AncestryDNA mothers 1886-1940) has rs3135006 (A = dbSNP's minor T, other strand) at
  P 3.3e-4, S9 meta P 3.1e-5, het 0.32 (q23, q24); added as a nominal proxy study. Rules learned: search Wright S8/S9
  by position near a lead, not only by rsID; an r² the lead review gives is checked against Ensembl's 1000 Genomes LD
  (`rest.ensembl.org/ld/human/pairwise/A/B?population_name=1000GENOMES:phase_3:EUR`) and cited in prose until RM3
  caches LD records (rs34831921 r² 0.97 EUR, rs3135006 0.38, D′ 1; rs3135006/rs3129720 CEU 1.0). No power claim
  without a quote. Genotype text says "linked to" where no quote gives a direction. Age DIRECT_WEAK (Joshi q9 at a
  SNP of r² ≈ 1). Exceptional survival kept 0: CHARGE P 0.003 at the tag is outweighed by the larger combined
  samples (Timmers Fig 4 at the tag, Deelen at the lead). The "25 signals" line had no quote and is gone.
- **81 FES/FURIN** (2026-11-11), tier A kept, advisor-checked. Lead rs6224 (Timmers 2019 Table 1, q18; PIP 0.22,
  C2); rs17514846 (Pilling) r² 0.92 from Open Targets' GCST009890 set, a proxy. Replication: Figure 2 source data
  sample b, P 0.013, the same pattern as 67 and 71. Effector E2 FES by L2G alone (FURIN 0.15; SMR names both, and SMR
  is not a colocalisation). Wright's S9 has nearby clumped SNPs (rs4702, rs2677737) with no r² to the lead: named,
  not scored, no heterogeneity. No mediator flag: Pilling's blood-pressure sentence is about the gene, not the SNP.
  Timmers 2020's cached text has no row for this locus; its MV P from Open Targets is not used. Scout's
  pmid-42928374 (gene-level FURIN pleiotropy) left queued, not cited.
- **Before the next locus: the lead's corrections to 71 and 67**, one commit per row, from its handout (kept at
  `~/.local/state/agent-seat-blueprints/handouts/session-44d9cb42-a3f8-47e0-b7ab-a8dbd8338890/delivered/20261110T234346Z-review-71-67.md`;
  read it whole). In short: B stands at both because a powered non-replication in an independent sample
  (AncestryDNA) is red-flag heterogeneity, the lead's rule for both; rewrite each verdict_reason to that; Wright's
  studies become `parental_lifespan_linear`, quoted heterogeneity; 71: Pilling's proxy C is the risk allele
  (`direction: risk`), healthspan 0 from Zenin's SD15 quoted, autoimmune/CVD direction words quoted or dropped,
  per-copy parental months; 67: settle the E3 gene rule with the advisor (then apply at 57 too), age UNKNOWN or
  INFERRED, Pilling's fathers N about 415000, unquoted values quoted from the cached supplements or moved to prose,
  "parents" not "fathers".
- Tools: `uv run loci fetch-supp KEY LOCATOR` caches a supplement as text (RM4; quotable under a `supplement`
  reading); since 78c7675 it reads a `.gz` with `--rows REGEX`; before that 6's healthspan was left on a db note,
  `db-gwascatalog-2025.01.09`, read with the scratch `tbx.py URL.gz CHR START END RSID...` (a remote tabix
  region read). Open Targets' lifespan sets at a locus: `ot.py VARIANT` lists every set the variant is in; filter
  by trait (the four-study `otstudy.py` misses Pilling's fathers GCST006701 and Wright's GCST009450).
- **71 corrected** (2026-11-11), the lead's review applied. Tier B on red-flag heterogeneity alone: replication is
  met (LifeGen without UK Biobank, Timmers' Figure 2 source data, now cached as `pmid-30642433` q12/q14; Deelen's
  SD1 look-ups q9-q11), and AncestryDNA's powered null (heterogeneity P 2.6e-3, Wright S9 q17/q18) caps it. Rule,
  the lead's, for every row: **a powered non-replication in an independent sample is red-flag heterogeneity and
  caps the row at B.** Healthspan 0 now from Zenin SD15 (`pmid-30729179#q4`, fetched from Springer's ESM URL);
  autoimmune direction from Joshi q11 (rs3184504-T raises type 1 diabetes); cancer trade-off from Timmers q7, no
  "slightly"; per copy, parents about 1.7 months ("nearly two months"). Deelen and LifeGen share the Rotterdam
  Study (Timmers q13). eLife source data is at `https://cdn.elifesciences.org/articles/39856/elife-39856-figN-dataM-v2.xlsx`.
- **21 IP6K1** (2026-11-11), tier A re-tiered (seed B), committed under D20 after a hold; the lead answered (a) at 639377669 and will read it adversarially. The lead's point, checked first: Timmers' "-+" at the lead is not an opposite effect but an unstable LifeGen sign (rs9855505, r² 1.00, reads "--"; 23 of 57 SNPs at P < 0.005 with the lead's frequency disagree): LifeGen does not replicate, at power about 0.4 from its SE at other loci (q19, q14), so not red-flag under 71/67 (put to the lead); Timmers rows for 3:49.75-49.90 Mb cached as `rows-c9881a08`). Rosoff's mvAge cited in the tier only. The lead's adversarial read (639380875): A holds under D21; corrected in one commit: power recomputed from UK Biobank's backed-out β (about −0.0176; one-sided 0.6 to 0.7, heterogeneity P about 0.055), genotypes per §6.2 (A/G the reference, G/G protective, A/A risk), PROTECT dropped, the meta row's METAL sample-size scheme, per-dataset genomic control and separate parental meta-analyses quoted (Wright q56-q58), AncestryDNA's GC P in the verdict, the direction order said as this reading's, the uncached Open Targets anxiety and QTL sets dropped. Rosoff's MOESM3 (Supplementary Tables 1-50) fetched without a 403 on 2026-11-11 (`pmid-37550455.supp-43587_2023_455_MOESM3_ESM.xlsx`). The hold, as it stood:
- **24 NLGN1** (2026-11-11), tier B kept. Rosoff's MOESM3 now fetches (it 403'd for row 21), so mvAge is a study row
  from Supplementary Tables 6, 7 and 10 (`pmid-37550455` q15-q20; ST07's input columns are recoded, so each input's
  direction is read from its own source). Frailty genome-wide at the locus (Atkins, by the catalog record at rs583514
  and Rosoff's look-up) is healthspan-class and Wright's viability result confirms only, so B (the lead's D23,
  2026-11-11, option (a)); modifiable through weight (D18.2) on the set leads' betas phased by frequency (Harris 2024's
  two sets dissent); no PROTECT token at 45/55 (as at 21); E1 NLGN1.
- **25 HTT** (2026-11-11), with 158 folded in (D14; rs82334 r² 0.66, the lead's shadow by z). Tier A (seed B): Timmers
  2019 genome-wide, replicated by Timmers 2022's FinnGen and Biobank Japan look-up (Supplementary Table 6 in MOESM1,
  the abstract alone says "independent"; rs362273 r² 0.67 EUR, 0.76 EAS, P 0.001 one-sided) and Deelen's 99th
  percentile (P 0.0093; 90th 0.19). The survival look-up is written `meta_analysis` with OWN_SURVIVAL; frailty
  (Atkins) `meta_analysis` with HEALTHSPAN, there being no frailty design. Atkins' P 3e-7 at rs61348208 carries a
  chromosome-3 label (RBM6) and is not read. E2 HTT on the one set holding the lead; mvAge's set (same signal,
  MSANTD1 L2G 0.55) would make it E3; told to the lead as a default. The seed's ADD1 (rs16843603) and MSANTD1
  (rs114298671) are separate signals (r² < 0.1); ADD1 looks like a B candidate under D16 (mvAge 4e-10, lifespan
  2.6e-7, FinnGen/BBJ P 0.042), no seed locus of its own.
  Corrected after the advisor's read: Timmers' set holds rs16843836 and rs82334 too (a credibleSets listing shows only
  25 locus rows; query a set's own `locus(variantIds:...)` for a PIP); phases shown by frequency and r² ceilings, never
  by direction; Timmers' Figure 4 look-up added with its D21 numbers; the conclusions say the SNP is not the
  Huntington's repeat. Owed: Timmers 2019's age-band source data (the seed's K_timmers2019_age_bands.csv) for the
  Table 1 rows (7, 12, 25).
- **The lead's batch-4 review** (2026-11-11; handout 20261111T113229Z-review-batch4, D25), one commit per row before
  row 33: 26 (80b7691, 00753fd) D held, genotypes neutral (D25.2), "flat or opposite", age_of parent with Deelen's
  parental definition (q81), the literature search recorded; 25 (295d2f9, 67b3d6c) A held, E3 with mvAge's set
  counted (D25.4), both calibrations stated (D25.3; mean-factor heterogeneity P 0.37 by my arithmetic, factor fixed),
  East Asian phase shown from frequencies; 29 (47b2a8b) general_ageing (D25.7); 31 (03d4ef5) Gurinovich's main text
  read, independence of Deelen shown as far as both papers go, but held at C and B put to the lead: §6.3 wants an
  effect size NECS does not print, and `check rows` lifts R-TIER-2 only on a second genome-wide study (D22.2 says a
  scoring-class replication). Scout got rs13141210 (28), ADD1 rs16843603 and, on its question, MSANTD1 rs114298671
  (25) (737f930, b3ccb2a). Lessons: `loci fetch-supp` renders a publisher PDF but not PMC's HTML or XML (file for the
  tooling seat, unattended); a PDF cached as `supp-` is read at depth `supplement`, and its quotes must avoid
  hyphenated line breaks and glued superscripts ("aFor"); a GRCh37 Ensembl record fetched under db-ensembl-116 passes
  the release check made against the main server, so say the server in the note (also to file); the fix helper's
  whitespace pattern eats indentation and newlines on a one-line field, so edit such lines with sed.
- **40 ABCC10** (2026-11-11), tier B kept (D18.3; no trade-off and no flag confirmed by D26.3, D26.4), row 39's shape: an mvAge lead with an independent nominal AncestryDNA replication at a tag (fathers, rs1214759), holding after Wright's genomic control. Lessons: Timmers' 1.2e-7 is `suggestive` (the check's band is 5e-8 to 1e-5), not `nominal`; a FinnGen null is calibrated within FinnGen against Timmers' self-scale β: APOE's factor (about 0.99 there) flags it, and D25.12's second factor is a mean over leads that hold up within FinnGen, never Figure 4's 0.42 (advisor), so unknown here; Wright S9's counted allele confirmed three ways (S8 prints A, the UK arm against LifeGen, Deelen's sign); Wright's mothers' lines 150 kb away are another signal (r² ≤ 0.16). The reference genotype first rested on 1000 Genomes EUR's pooled 0.35, within a standard error of the 1/3 crossover; every large sample (gnomAD NFE, LifeGen, Deelen, FinnGen, CEU) puts C/C first, so C/C (advisor): near the crossover, read the large samples. Trade-off first written on eGFR (the longer-life C lowers it); the kidney's disease endpoints (acute renal failure at the lead, three chronic sets at neighbours on T's haplotype) run with T, so no trade-off, preventable as row 27, put to the lead. Anchor Open Targets' beta sign on a SuSiE-inf set, not a PICS one (PICS copies the catalog's beta).
- **41 PRDM13** (2026-11-11), tier D from B (argued on the overfit source since D26.10; Woolf SE 0.70, crude OR out of variants[]), row 19's paper and row 26's shape. A discovery whose own allele frequency is wrong by two orders of magnitude: NECS's controls 0.0004 against gnomAD NFE 0.097, the LGP with no carrier against gnomAD ASJ 0.13. Lessons: when a summary-statistics file lacks a SNP, look for an indel at the same spot (Deelen's 6:100051298:ID, the deletion rs66927770 with its anchor base; Ensembl's region overlap listing shows dbSNP's joint CG>A record); FinnGen types SNP and deletion together. A 7-digit position regex (`996[0-9]{4}`) silently matches 9.96 Mb, not 99.6 Mb: count the digits. A positional regex for Zenin's deposit must not assume the delimiter (`\b100053621\b` works; `,6,…,` and `\t6\t…\t` returned nothing), and an empty result needs a positive control in the same regex before it reads as absent (advisor). Merged rsIDs (Ensembl's synonyms) go in the rsID regex too. A proxy leaning the discovery's way is kept out of `studies` when it is not counted: a study entry is how a counted replication is written. `unsupported` grows by one per row, the empty age-of-action cites. Where a red flag's scale is uncertain, state the smallest factor at which power and heterogeneity still flag (here 0.055) instead of two calibrations not at hand (advisor). Proxies at r² 0.6 leaning the discovery's way are named, not counted, below the 0.8 used elsewhere; put to the lead. Open Targets `variant null` was retried by study (GCST012419's five sets) and under the deletion's id before C4/E4.
- **42 BEND3** (2026-11-11), tier B kept (no PROTECT token confirmed, D26.5), row 5's shape (same Pilling analysis). Lessons: Timmers' Figure 2 source data's discovery column for a Pilling lead is the attained-age result, not the analysis that made it genome-wide; say which β the power is computed against. Wright's Table 9 label was a strand complement again (A for a T/C SNP): orient it by the UK Biobank arm against Timmers' line for the same SNP. With D′ 1 the nesting of a weak tag can be read from r² and the frequencies (only one nesting fits), derived, not phased. FinnGen under APOE's factor alone settles "no flag" when power is under 0.8: the uncomputed second factor cannot raise one. A `fetch-supp` of FinnGen's suffix-less `.gz` needs `--name …tsv.gz` (refused otherwise). The catalog's `snp_effect_allele` on an association with no estimate gives no direction. No PROTECT token where no disease is known at the locus (row 21's reading). Semantic Scholar was rate-limited: five services answered. `unsupported` grew by two here: the empty age-of-action cites and the empty pleiotropy cites (as at row 5; `check rows -v` lists them). Open Targets was retried by Pilling's two studies (GCST006702, six sets; GCST006698, two), none at 6q21 (advisor). A 99th-percentile APOE factor borrowed from the 90th's ε4 line is said so.
- **Settled (D26.13, 2026-11-11): `nominal` for a one-sided pass printed two-sided.** A study's `p_one_sided` holds half
  the printed P; `p_value`/`p_value_num` stay as printed and the band reads `p_one_sided`. Applied to the counted derived
  passes of 2 (Timmers, Deelen 90th), 4, 10, 12, 14, 17, 18, 29, 36, 39 (90th, 99th), 43, 67 and 93; row 2 dropped
  PROTECT:ABSENCE_OF_RISK. Left: 37's AncestryDNA (no source names the proxy's effect allele, so §6.3 fails), 27 and
  71 (pass raw only; D26.1 reads after Wright's genomic control, one-sided 0.065), 11 (the 99th's 0.031 sits in the
  90th study's text, no study of its own), 38 and 103 (Timmers' printed one-sided 0.056). On 29, 36 and 93
  `p_one_sided` is half the raw printed P, while D26.1 reads after genomic control (0.041, 0.028, 0.038): all pass
  either way.
- **47 AP5Z1** (2026-11-11), tier B kept (no replication_failed since D26.3: one calibration unknown sets no token; age UNKNOWN, D26.9). Lessons: the seed csv's quoted fields break `awk -F,` (locus 47 printed nothing); read it with Python's csv. A merged rsID shows as Ensembl answering with another `name` and the seed id among `synonyms`; the row carries the surviving id and the old one costs grain (Pilling prints only the old). Pilling 2016's per-variant numbers are in Supplementary Table 2 (top 1,000 per GWAS) and Table 4 (a-priori SNPs, APOE included), reached through Europe PMC's `PMC.../supplementaryFiles` zip, which `fetch-supp` renders. A BOLT-LMM β on a binary outcome is a risk difference; β/(p(1−p)) overshoots for large effects, so take the odds ratio from printed counts (advisor). For a parental top-1 % discovery, APOE's factor comes from the same paper's top-1 % rs429358 line; with no mean factor at hand, state the smallest factor that still flags (row 41's lesson). An indel is found in FinnGen by position (T>TC at the anchor base), not in Deelen or Zenin (SNPs or other indels only): carry the paper's own proxy. Zenin's file is tab-separated: a delimiter-free position regex plus a proxy as positive control.
- **53 EPHX2** (2026-11-11), tier B kept (seed B), row 67's shape: a Pilling 2017 locus replicated in AncestryDNA and
  FinnGen but failing, powered, in Timmers' LifeGen-without-UK-Biobank sample (Figure 2 source data, whose P is
  one-sided). Lessons: my default, put to the lead, calibrates Deelen from the discovery's own effect (D21's wording), not
  Timmers' pool, which holds the failing arm (from Timmers' 0.0247 the mean factor gives power 0.71 and no flag; from
  Pilling's 0.0303, 0.85 and a flag); rows with a Pilling discovery (6 at A among them) are unswept under it. Read a credible set's study before reading its trait as a route: the two never-smoking sets at the lead are
  UK Biobank's African and East Asian subsets of a few thousand. Ensembl's VEP puts the lead in GULOP's intron, not
  EPHX2's. Row 67 lacked the `replication_failed` D25.13 gives a failing sample; added. Put to the lead: E2 GULOP on
  a single-cell pseudogene eQTL alone (default), against E3 or E4 if such a colocalisation should not name a gene;
  `general_ageing` (default) against `smoking_lungs` (rs11780471 nearby is a smoking locus, the lead's tag a lung
  cancer lead). Row 71 also owed `replication_failed` (AncestryDNA mothers fail); added. The lead's D27.7-9
  (639598849): E3, GULOP the candidate in prose (a colocalisation its own source QC-flags names no effector; 36's
  carried no flag); `general_ageing` kept; the calibration from the discovery's effect kept, and every Pilling-discovery
  row is swept under it, 6 first, each tier move reported to the lead.
- **D27.9 sweep** (2026-11-12; the lead, 639598849): red flags recalibrated from Pilling's own effect (Timmers'
  Figure 2 discovery column, Timmers' scale) at every row whose discovery is Pilling's: 5, 6, 37, 42, 53, 67, 71, 81.
  Tier move: 6 A to B, and not from the calibration: the sheet's LifeGen-without-UK-Biobank line for rs602633 was never
  read (row 6 was committed eight minutes before the sheet's first reading, for 71) and fails on the same scale (power 0.92, heterogeneity P 0.0075); `replication_failed`.
  Deelen at 6, 81 and 42 flags under APOE's factor only (now written into the tests); 67 and 71 replicate at Deelen, no
  new flag (67 is a fathers' discovery, the same edge as 37 with no flag either way); 42 holds B on a default put to the
  lead: from Timmers' attained-age column no flag, but its genome-wide age-at-death β carried to Timmers' scale (Table
  1's SD, about 0.031) fails LifeGen (power 0.98, P 0.033) and flags Deelen's 90th under both, which would be D; 5 has no calibrated test (its sheet line's SE 0.055 is unpowered); 53 was done on the rule. 37 holds on a
  default put to the lead: Pilling's both-parents effect (P 3.5e-6, β estimated from the P) gives a flag under APOE
  only; the mothers' β would flag the 90th under both. Rows 8, 12, 46, 57, 80, 93 cite Pilling but rest on another
  discovery. Lesson: check every row's lead and proxies against Figure 2's sheet, not only new rows (one grep; the
  sheet's other uncited lines are 5's, unpowered, and 57's, which replicates at one-sided 3e-4).
- **D27 applied** (2026-11-11; the lead, 639592692), one commit. 51's Foote entry to `MULTIVARIATE_AGEING`, B on
  D27.3 (healthspan + kept, read for the cell as at 43); 43's and 27's prose call Foote's factor multivariate; 49's
  dataset 2 is the discovery's own heterogeneity (D27.1), not a D25.1 test; 52 descriptive (D27.5); 50 and 48 stood.
  D25.5's reason covers any scoring-class set the tier does not rest on (D27.6, my (a)): 43 (Foote PIP 0.065) and 27
  (0.043) keep C4. When ABO, IGF2R, POM121C, GBX2/ASB18 and HP come up,
  Foote's factor is `MULTIVARIATE_AGEING` from the start.
- **D21 sweep of 21 and 80** (2026-11-12), one commit, the Deelen entries no calibration had reached. 80 moves A to B:
  Deelen's 90th and 99th lines at 15:78817929 fetched (`rows-0ade679b`, new quotes pmid-31413261 q141, q142) and
  Figure 4's own CHRNA3/5 line quoted (pmid-30642433 q251, flat, Alpha 0.05); from Timmers' 0.0437 the 90th flags
  under both factors, and so it does from Wright's AncestryDNA effect and from anything above about 0.037, counting the mean factor's
  own SE (heterogeneity P 0.02 from Timmers').
  `replication_failed` on the 90th; the 99th flags too but its APOE factor is borrowed, so stated only. Wright's P
  is now read after genomic control (5.17e-8, D26.1), still significant at the paper's Bonferroni line, so not D. Put to the
  lead: keep A on the age fade, since Figure 5's 80-90 band under the mean factor gives power 0.88 and heterogeneity
  P 0.12 to 0.17, the reading most favourable to A (a hazard at 80-90, not cumulative survival). 21 holds A: the 90th replicates, and the 99th leans the same side at power 0.70 and 0.23 from Timmers' β
  (Wright prints no pooled effect, D20).
- **D28.4 sweep** (2026-11-12; the lead's batch six), one commit: uncalibrated Deelen nulls on B rows whose every
  independent look is flat or against. Found by scanning every B row's Deelen entries for a statistical_test naming
  both factors (the scratch scan), not from recall. Computed where the discovery is on Timmers' scale: 7 MAGI3 and 38
  HLA-DQA1 flag under APOE's factor only (mean factor power 0.45 to 0.87, heterogeneity P 0.13 to 0.56), so no flag
  and no move. Not computable, so unknown and no token (D26.3, D28.1): the multivariate discoveries 4, 15, 20, 24 and
  50 (Rosoff's mvAge and Timmers 2022's factor scales, no printed conversion to Deelen's) and the healthspan
  discoveries 17 and 35 (Zenin's scale). Not in scope, each with an independent pass that a flag cannot undo: 11
  (Deelen's 99th one-sided 0.031), 14, 36 and 47 (a nominal Deelen percentile), 40 (its nominal replication). 18
  already carries `replication_failed` on a same-scale test. Corrected after D28.11: this entry first said 4 and 20
  have Deelen nominal against the allele. Wrong: both entries are written for T, the risk allele, so Deelen favours
  the longer-life C (4: P 0.036 and 0.052; 20: 0.027 and 0.0023), as both rows say, an mvAge input and no look
  against. D28.11 rests on that misreading; told to the lead, rows unchanged. Lesson: read `direction` with
  `effect_allele` (the same error as the first D28.3 scan).
- **77 APBA2** (2026-11-13), tier C under R-TIER-2, row 19's shape. Lessons: for an NECS SNP, read gnomAD first-hand (Open Targets' alleleFrequencies) when Ensembl's record has none, and check Park's line against its own 0.1 % filter before it fills a cell. `effect_measure` takes beta, HR or OR only: a score Z goes in the test text.
- **78 CIBAR1P1** (2026-11-13), tier B kept, rows 24 and 69's shape. Lessons: an A/T lead near 50 % takes its strand from a non-palindromic neighbour and its phase from CEU, where frequencies decide (GBR and pooled EUR fit both phases); Wright's Table 9 can hold several representatives of one signal, and D29.18 is read per line (put to the lead).
- **79 SEMA6D** (2026-11-13), tier A on a fathers' stratum hit plus Wright's Table 3 replication. Lessons: Wright's Table 3 names its own lead per Pilling locus, the D29.3 exception; a reading heading holds one depth only (`full_text` or `supplement`), so a note reading both gets two headings.
- **82 CASC16** (2026-11-13), tier B on the seed lead. Lessons: a FinnGen line cannot be a study entry (a database release; the model refuses it); no row carries two variants, so a second seed rsID with its own signal is named in the reason; a shadow test (r times the lead's Z) shows whose lifespan evidence a nearby hit's lines are.
- **83 FTO** (2026-11-13), tier C, then B on Foote's sets at an r² 1.00 proxy (70e4f46). Lessons: Wright's Table 8 and Table 9 print one AncestryDNA β under complementary labels (Table 8 in lifespan orientation, Table 9 on Pilling's Martingale scale); Pilling's deposit settles which allele each counts. Compaction keeps failing because the pane is focused 29 of 30 tries (three times on 2026-11-13): file to the kit at idle. Lesson: page every credible set of a lead (1,701 here; the first read took 200) and query Foote's seven deposits beside the longevity studies: the miss came from both.
- **84 CETP** (2026-11-13), tier C. Lesson: a pleiotropy-track (H-only) locus is R-TIER-4's; read all of a lipid lead's credible sets for the trade-off (here AMD). Kit issue #460 filed for the focused-pane compaction. Tooling item to file at idle: `loci check quotes` reads a quote only on word boundaries, so an abstract whose section labels are glued to its sentences ("sizes.ResultsHigh", "participantsIn") fails a verbatim quote; the refusal says not_found, not why.
- **1 ECE1** (2026-11-15), tier D from C (b7173d6, then the correction), row 94's shape. Lessons: Deelen and LifeGen share at least the Rotterdam Study, so say 'no UK Biobank in Deelen', never 'no shared data'; Deelen's UK Biobank validation (Table 3) covers only its European loci; `unharmonised` is a variant written on its risk allele, so carry the longer-lived allele (OR inverted, as 89); Foote's deposits 46 and 50 read back incomplete or empty under fetch-supp (46 stops early, 50 returns the header alone), so a missing Foote line there is unread, never absent.
- **9 PMF1** (2026-11-15), tier C kept (f5149e5, f2acfb3). Lessons: the neutral genotype is the most common one, which is the heterozygote whenever the minor allele is above 1/3 (requirements, genotype); check the 2pq against the homozygotes, never copy the reference from a row whose lead has another frequency. Check a printed OR's interval against its P (log-interval width over 3.92 gives the SE): Deelen's Table 4 at this locus disagrees with itself, so both are kept as printed and the disagreement said. Open Targets' locus lines at the queried lead print no P, so never write 'none genome-wide at the lead' from them. A D25.3 flag under one calibration only is no flag.
- **Owed (2026-11-15, the lead 640396592):** Foote's deposits 46 and 50 are whole (to chr22, the cached sha256 match) with gaps: 46 none on chr10 123,058,176 to 127,688,989; 50 none on chr10 119,377,200 to 127,711,500 nor chr1 53,723,495 to 57,783,448. Write 'not in Foote's deposit (a gap from X to Y)', untested, never 'unread', in batch eleven's corrections (134 both factors, 3 F4, 1). Open: at row 9 (chr1 156.2 Mb, outside every gap) both deposits returned the header alone, so check the row pattern or the deposits' position format before row 9 says 'empty'; row 9's wording is owed with that.
- **22 KALRN** (2026-11-15), tier D from C (577905d, then the correction), row 1's shape. Lessons: an indel has no line in Timmers, so test at a CEU proxy at r² 1.00 and phase it by frequency; Zenin's file is tab-separated, so window it with tabs or by the proxies' rsIDs; where Deelen prints a Table 3 UK Biobank line, test it on the discovery's own scale beside the converted Timmers test and say both; scan Timmers ±500 kb, not ±100 kb, and state the half-effect check; a multi-allelic indel rsID gets a locus block with the VCF ref (row 47), and the module is told. Foote windows with no line: bound the deposit gap before writing untested, never 'unread'.
- **34 LINC01411** (2026-11-15), tier D from C (b29509c, then the correction). Lessons: before an indel's allele is taken from a table, check its printed frequency against gnomAD and against Park's UK Biobank file; Deelen's indel labels can disagree between its own tables, and where they cannot be settled the variant's direction is unknown, both readings are written, and a pass that exists only under one reading goes to the lead; test Deelen's Table 3 at the indel on the discovery's scale first, it holds whichever way the labels run; a proxy's expected effect scaled by r is the row's own step, say so; a deposit P is not the column beside it (FinnGen's af_alt). Fetch every Pilling deposit by rsID, and enter the absences in their notes.
- **107 SLC16A6** (2026-11-15), tier C kept (5512863, then the correction). Lessons: a PMID title check is not the literature search; run the rsID and the gene with longevity terms on every row, and `paper_citations` (citing) where the discovery paper is a single recent study, not a consortium paper with hundreds of citing works. For a rare discovery, compare each arm's copies with gnomAD's frequency (Poisson) and read the sex columns: here the signal was the controls' deficit. An absence in a deposit is stated without a guessed reason, and a source not looked at is not named. Quote the cohort's age definition before choosing a study design. A note's absence entry takes the note's own reading kind (record for a database).
- **109 PSMF1/RSPO4** (2026-11-15), tier D from C (eb0e54d, then the correction). Lessons: a case-control discovery whose overall frequency sits far below every other sample's gets its arms solved from the OR and the counts and each compared with the matching reference (D31.10); here the long-lived sat at the reference and the controls carried the signal, so the flags that tested its Beta had nothing to test. An abstract's 'confirmed' variant is checked against the paper's own sheet before the row says it is not this one. A replication the papers do not separate from the discovery is not independent (D19.1's last clause). Row 62 owes the same frequency check and Deelen reading.
- **110** (2026-11-15), tier D from C (293a780, then the correction), row 1's shape. Lessons: Deelen's Table 3 'parental lifespan' line is Timmers' own data reprinted, never a second test; its 'parental longevity' line is per offspring allele, so test it against half the discovery's effect (22 and 34 corrected the same day). On a D row, a cell is − when any study gives one-sided P < 0.05 against and none gives + (D28.3, D28.10): check Park and Timmers for it. A band in a header or phenotype comes from Ensembl's overlap lookup, never from memory. An empty LD fetch at r² 0.5 is checked at r² 0.1 before the row says the variant has no proxy. Read a paper the rsID search returns in full before describing it.
- **113** (2026-11-15), tier D from C (febee34, then 040f564 and ddda89d), row 72's shape: an East Asian discovery that powered European samples on the same haplotype contradict. Lessons: when a paper's validation cohort is all cases, find where its controls come from (a figure caption, here Fig. 2's 65-75 controls) before calling it independent; say unknown only when the paper leaves it open. Run the D31.10 frequency check against every reference the paper prints, and say which side misfits; the conclusion should hold under the reference read too. Parse Ensembl's LD listings line by line, never by field order (`paste | sort` dropped lines whose r2 came first). When the discovery and the test are different ancestries, check the reverse LD (no CHB partner missing from CEU) before saying the European look-up tags the same signal. State how far down the flag holds when the discovery's design inflates its OR (short-lived controls). A quote must not mix a line-break hyphen joined with one kept: the check reads the cache all one way or the other.
- **119** (2026-11-15), tier D from C (f451490, then 087ced4), row 113's shape with D31.10 (controls short of Taiwan Biobank, P 9e-7). Lessons: read every partner a claim rests on, not the first few: 'as are the rest' had six of fourteen unread; an absent one is untested. Before solving case and control frequencies from a printed one, establish what the column is (a variant printed in two analyses that share controls settles pooled against controls'). When a European factor leans the discovery's way at nominal P on a D row, say why it is not row 18's lean. Give a validation its own study entry in every row of the paper alike. Run the subset quote check before the commit, not after.
- **116** (2026-11-15), tier C kept (459279a, then the correction), row 130's shape: a sub-genome-wide East Asian discovery with an independent East Asian replication, powered European failures. Lessons: a meta-analysis that holds the replication inside it is not the discovery's genome-wide P (B would count the replication twice). Run D31.10 on a replication sample against every reference near its origin (Hainan is southern: CHS, CDX, KHV), not only the paper's, and count the reference's own sampling error; say which side the tier rests on. An East Asian claim needs an own-ancestry look-up before Europe decides it: search the cache for the rsID uncut and run the citing papers. Re-read a 'not row 18's lean' sentence once every European line is in (Foote arrived after it was written).
- **D40, batch seventeen's corrections** (2026-11-16). Lessons: a healthspan anchor still needs its own co-occurring
  lifespan study (§4.5), so D39.18's per-study ranking never skips that gate; two z values within one standard error
  of their difference rank neither (D40.3); a credible set's printed β is its lead's, never a member's; a page of
  `locus` rows is truncated at its size, so ask for `locus{count}`; cite the haplotype counts, not one person's
  genotype line.
- **169, 82's second signal** (2026-11-16, 792f2ce). Lessons: D39.18 reads each study's stronger line at its
  marginal and conditions only the weaker, so one row can be genome-wide in one study (Zenin) and flat in the rest
  (Timmers, Pilling, Deelen, FinnGen, where the seed's lead is stronger); cells follow the conditioned reading.
- **168, 53's second signal** (2026-11-16, 8c08388). Lessons: run the conditional both ways; at r +0.387 the
  candidate fell to nominal and the seed's own lead fell under 5e-8 in its discovery, which is the seed row's news,
  not the candidate's. Use the published meta's z for D39.17's conditional, never a pool of its arms (Wright's printed
  meta is not the plain inverse-variance pool: 4.29 and 4.33 would pool to about 6.1, it prints 5.53).
- **165, 166 and 167, the second signals at 37, 52 and 99** (2026-11-16, b3f3ebc, d8fc413, 603292a). Lessons: read the
  phase on the healthier alleles before any conditional, since the sign of r decides whether conditioning lowers or
  raises the z (167: r −0.018, so the lead's own z can only lift it unless it runs against its lifespan side); a sign
  convention per table again (Rosoff's frailty input is reverse coded, q2, so its A −0.0188 agrees with Foote's A
  frailer); where a published meta is the anchor (D39.17) both arms of the seed lead must be quoted, or the tier stays.
- **163 and 164, 25's second signals** (2026-11-16, 4f0bb15). Lessons: read which column holds the effect allele
  table by table: Rosoff's Table S6 prints it second, Table S7 and ST10 first; check it against a SNP whose allele is
  known (rs28637671) and against the lifespan look-ups before computing anything. A coupling read on the wrong alleles
  turned two C rows into apparent genome-wide survivors. `scratchpad/phase.py` counts 1000 Genomes EUR haplotypes for
  any pair.
- **162, the first second signal** (2026-11-16, 352bfc5). Lessons: never re-fetch a fixed-name cache file a note quotes:
  a re-fetch reorders fields or drops ones the old query asked for (q5, q439), so look-up scripts now skip any file that
  exists. Independence of a second signal (D39.14) wants a printed conditional or joint analysis; failing that, read
  the signal's own set's members against the seed lead's proxies and derive a conditional z under both couplings, and
  say which it is. Wright's Table 9 counted allele is fixed by matching its UK arm to Pilling's line digit for digit.
- **Batch sixteen** (2026-11-16; 75e32cb to 57a89ca). Lessons: §4.1's clause compares the A pair, anchor and replication,
  whichever came first (D39.7); "one unit" across a binary and a continuous measure can be z over root N, said as SD
  per allele, with its caveats named (145). A live read moves nothing until cached and quoted: Open Targets'
  `credibleSet(studyLocusId){colocalisation{...}}` caches a coloc; an eQTL set's colocalisations list the GWAS partner
  when the GWAS set's own list does not. A proxy's healthspan needs its LD, the allele coupling (frequencies at r² 1.00)
  and every factor read, so "both ways" is checked (129). A legend that leaves a column unexplained is said so (B7's Het).
- **35's calibration** (2026-11-16; a5a1426, then 782956b). Lessons: before computing an owed item, find the decision
  that owes it. I first extended 35's LifeGen-scaled Deelen test to the 99th (D31.4), when D29.1 had already ruled
  that a Zenin healthspan discovery's flag is unknown (D27.9: no conversion), as 63 and 66 read it.
- **62 and 103 re-reads** (2026-11-16; 2684941, 37549e1). Lessons: D31.11 and D31.3 are mirror tests. D31.11 asks whether
  the discovery's arms show anything against the reference (62's long-lived far above it: the Beta stands); D31.3 asks
  whether any line outside the discovery's biobank passes its way (103's at a proxy: C, not D). Look the proxy up in
  FinnGen too: an HLA lead can be missing there while its tag is present.
- **D34.1's sweep** (2026-11-16), no flag moves. Lessons: a D row cannot meet D34.1, since an independent genome-wide
  pass in the failing ancestry is already D25.1's pass; read the B and C rows only. "Independent" and "same class" do
  the work: a meta with UK Biobank in it (Wright's fathers) is not independent of a UK Biobank discovery, and a
  parental-lifespan hit does not outweigh an extreme-survival failure (80).
- **D37.1's Fisher sweep** (2026-11-16; 06a1ffc, 2aaf985): 107, 109, 120, 121, 124, 125, 126, 140. Lessons: Ensembl's
  `variation?pops=1` record gives each population's allele counts; quote both alleles (all three at a multi-allelic
  site) so the allele number is a sum of quotes. The reference's error matters only where its count is small: gnomAD's
  exomes barely move a P, its genomes and Ashkenazi sets do (120's look-up crossed 0.05). A sample with no printed size
  (SICS) leaves the Poisson form, said as such. Scratchpad fisher.py (or= for a non-null OR) and fx.py (whitespace-
  tolerant edits).
- **117 GRIK2 back to D** (2026-11-16; d70545d, D39.6 withdrawing D39.3). Lessons: before calling a paper's line
  unquotable, grep the whole cache for the rsID: review papers reprint earlier hits in their supplements (Deelen 2019's
  Supplementary Data 1, Zenin 2019's Supplementary Data 15), and a reprint in an article's table meets D12. `loci
  fetch-supp` renders no text from PMC's per-table HTML page (refused, 2026-11-16).
- **97 C20orf187, D37.4's re-read** (2026-11-16; 8431cb0, then 5bf56e6): healthspan stays 0. Lessons: before a
  later look fills a D row's cell, check whose sample it is: Foote's factors take UK Biobank in through Pan-UK Biobank,
  so on a UK Biobank discovery D30.17 bars its `+`. A decision saying "re-read" is not "becomes +"; read the bars
  (D28.10, D30.17) beside the rule it names before committing the cell.
- **129 KANSL1 with 142 MAPT, and 117 GRIK2** (2026-11-16): 129 tier B (7800e16), 117 to C (08f1c7f). Lessons: a fold is
  filed under the lowest seed id even when it carries the other id's variant (D14, enforced by the check; D39.2 as
  amended). Run `loci check rows` on a decision's shape before writing it out. At an inversion a SNP may sit in thousands
  of Open Targets sets; query the root `credibleSets(variantIds, studyIds)` for the paper's own sets, since the
  variant's own page holds 200. Ensembl's LD panel may lack a common SNP entirely: say so, never read the gap as r² 0.
  Pilling's attained-age β is shorter life when positive, and its top-10 % β is the chance of long-lived parents.
- **115 KLF3** (2026-11-16), tier B (5edff69), the first brain-age row (D37.3). Lessons: Jawinski's Supplementary Tables
  B7 (discovery against replication) and B13 (the meta-analysis) carry the per-variant lines; filter the 67 MB workbook
  by rsID and by cytoband, since a locus's discovery lead may be another SNP (17q21.31's are KANSL1 indels). The brain
  age gap's other GWASs in the Catalog (Zhao, Leonardsen) are UK Biobank too, so not replications. Never put a bare
  interpreter in a command, even as a no-op: one waited on stdin until stopped.
- **161 BLNK/DNTT** (2026-11-16), tier B (b6e66f8), row 105's shape without a second paper. Lessons: Open Targets may hold no
  set for a clock lead it has the study for; then C4 and E4, said with the one set it does hold. Copy a deposit's P as
  printed (Pilling's 0.2, 0.6), never rounded from memory: the subset check passes the quote, not the prose.
- **149 CREB3L3** (2026-11-16), tier B (42921e8), row 128's shape. Lessons: a locus-to-gene score under 0.5 with one gene
  listed is still E3 without a colocalisation read, however close the variant sits; name the expression set. The GWAS
  Catalog's REST answered 500 once and served on the retry: a 500 is unknown, never an empty record.
- **145 TSC22D2** (2026-11-16), tier A (7437d37), tiered from Thompson 2019's 205,011 men with 23andMe and Biobank Japan
  its replications; the seed's Wright 2017 is under 100k. Lessons: an indel's look-ups miss at Ensembl's position; take the
  VCF position from Open Targets' variant id (probe `3_POS_REF_ALT` by rsID when the first id returns null) or the paper's
  own table, here GRCh37 3:150,018,880, one base before Ensembl's, and rerun every deposit there (Deelen calls it
  `3:150018880:ID`, d/i). Timmers, Pilling, Zenin and Foote hold no indel line: untested. A men-only trait gets no
  `sex_specific` token, since no test of a difference can exist (D16); the prose says it.
- **153 TERT and 160 STN1** (2026-11-16), both tier A (160 by D39.1). Lessons: §4.1's smaller-effect clause reads with its
  direction: the replication against the discovery, the discovery being the seed's study (D37.11); a replication larger than
  the discovery is no shrinkage. Compare marginal with marginal; print the joint estimate beside it. Codd 2021's Table 1 holds
  secondary sentinels with a blank locus cell (rs7705526, rs9419958), so search it by rsID, not by gene.
- **143 NAF1 and 144 POT1** (2026-11-16), both tier A. Lessons: Li 2020's lead is often not Codd 2021's sentinel; find
  the lead in Codd's Supplementary Table 3 (its locus number) and the sentinel in Table 1, take the pairwise CEU r², and pair
  the alleles by the minor-allele frequencies before reading Codd's side; the lead inside Codd's set satisfies D38.5. When a
  notes script fails partway, cut the applied sections before rerunning, and never name a loop variable R (it shadowed the
  repo path). Foote's deposits: the third column is the effect allele; 046 general, 047 to 052 factors 1 to 6.
- **141 NDUFV3** (2026-11-16), tier B (ae35e1c). Lessons: a marker whose only large study is unreplicated is §4.1's B even at
  P 1e-48; before saying no second sample prints it, re-fetch each candidate supplement with the new rsID, gene and both builds'
  positions in `--rows` (a cached rows file was filtered for other rows' SNPs and proves nothing about this one), and say in the
  row which keys each search used. A stop-gain on the MANE transcript is E1 whatever L2G says; the expression sets' sign (T
  lower NDUFV3) is Open Targets', since Gupta's Table 4 prints colocalisation without a direction.
- **Batch fifteen (D38) and 132 TERT** (2026-11-16). Lessons: a marker's cells read two-sided at 0.05 with the side named, and every marker genotype gives calendar age, not lifespan evidence, as the reason for no score (D38.6, D38.7). An equivalence test with a wide margin says nothing about shrinkage: test heterogeneity directly against the estimate both papers print on one scale (Koller and Zaidi against Longchamps); a replication can pass and still be "much smaller" (106). A P back-solved from the article's own interval is the article's figure, marked derived (D38.4). §4.1's tag clause reads the credible set the causal level cites (D38.5). Look for the large later GWAS in the evidence CSVs when the Catalog and Open Targets miss it (Codd 2021). A big supplement zip can break the renderer (Codd's 20 MB PDF): fetch the one table file from the publisher. A non-breaking space inside "et al." fails the quote check: end the quote before it. A database release cannot be a study entry; it fills a cell from an axis cite. Before folding two leads, read which one each trait's own credible sets hold (132: IEAA at rs2736099, telomere length at 30's rs2736100) and how their trait-raising alleles couple.
- **128 F2RL3/SIN3B** (2026-11-16), tier B, ancestry_specific:afr. Lessons: McCartney's Additional file 2, Table S4, prints every clock lead with its effect allele (refA) and the ancestry analysis that found it, so 105, 149 and 161 now have the paper's own line (q9 to q12); read which analysis a lead comes from before reading European deposits (rs2227341 is African American only, A 0.06 % in Europeans). A GrimAge locus at a smoking CpG gene (F2RL3) may move the clock through that probe, not ageing: name it. Park's deposit β is a Martingale residual (positive more deaths), its allele columns swapped; copy an existing row's study codes (OWN_SURVIVAL, own_survival_cox, age_of participant) rather than writing them fresh.
- **114 TFAM** (2026-11-16), tier A (seed D), the first marker row at A; 106 LONP1 raised from B to A with it. Lessons: a Catalog-only figure is a cue to reach the supplement, not to settle: Gupta's per-variant tables were in Europe PMC's `supplementaryFiles` zip all along, and `fetch-supp --rows` keeps only each sheet's first caption line, so add the legend's own words (`AF_Allele2: allele`) and the column header to the regex; `--only` does not filter zip members. Read Supplementary Table 1 before naming a GWAS's sample: Gupta's 274,832 includes All of Us, but its copy-number GWAS is UK Biobank's alone (106 had said otherwise). An independent replication can sit in a small paper's comparison table (Koller's Table S11 against Longchamps), found by the rsID search; check its counted allele on the paper's own lead against its text (rs4895440: text +0.09 per effect allele, table a −0.0855, so Effect is per Allele1). A replication table's equivalence test answers §4.1 B's 'much smaller effect' clause. Where the minor allele is above 1/3 the heterozygote is the reference genotype (row 9's lesson).
- **30 TERT** (2026-11-16), tier B kept, 23's pattern. Lessons: check whether a paper's own replication set holds the marker line before calling it replicated (Codd replicated only its suggestive variants); filter a Catalog record of 60-odd lines by trait and allele before quoting, and quote only what the row's prose names; a marker locus with no leukocyte telomere set in Open Targets is C3 on the set that does hold it.
- **23 TERC** (2026-11-16), tier B kept, the marker pattern (D32, D37.12). Lessons: a marker row grades the marker's own GWAS under §4.1 (N ≥ 100k and an independent same-allele replication for A); a study whose counted allele is not printed cannot be a study entry (§6.3 asks effect_allele), so cite it on the tier and say its side is inferred. Read the trait id off the Catalog record (OBA_0003784 for telomere length). PMC's BioC service (`.../pmcoa.cgi/BioC_json/PMCxxxx/unicode`, `--name bioc.json`) caches an author manuscript Europe PMC lacks. Read both pages of Open Targets' credible sets (size 200, then index 1). L2G scores protein-coding genes only, so an RNA gene's locus is E3 when L2G names a neighbour. A deposit may lack a common variant by rsID and by position (Pilling here): record it as untested.
- **Batch fourteen's corrections** (2026-11-16, D37; rows 111, 123, 138, 139, 140, 146, 147, 148, 150, 151, 152, 154, 155, 156; d261b34 to 98d2df0). Lessons: every frequency comparison is Fisher's exact on both counts, the reference's count as printed (D37.1); keep one solve-and-test helper (scratchpad hs.py: solve per Alt from pooled frequency, OR and counts; Fisher two- and one-sided) and run the point, the pooled frequency's rounding and the OR interval through it every time, since a call can move with the test (148's read went from Poisson 0.041 to Fisher 0.059; 150's fragility is one-sided 0.054 under Fisher, 0.048 only under a normal test). Every Hsieh row names its gnomAD EAS, 1000 Genomes EAS, CHS and Taiwan Biobank branches with each one's call. Before writing "not reached" or "unread", try Europe PMC's `supplementaryFiles` for a preprint (`loci fetch-supp KEY URL --name x.zip`; a suffix-less URL is refused) and read a figure image by eye from a scratchpad copy, saying it is approximate. A P printed in inline mathematics is split by the cached text's markup: quote the plain run after it (Park q154). A Martingale-residual β scales with each sex's cumulative hazard: give a sex contrast on both scales. A note's front-matter depth must match its deepest reading (raise it when a supplement reading is added).
- **159 HLA-DQB1** (2026-11-16), tier C (D16, D23). Lessons: a genome-wide frailty locus with every printed lifespan look leaning its way short of 0.05 stays C; FinnGen's P 0.033 fills the lifespan cell and lifts nothing (D29.1, D35.1). Check LD to an existing row at the same gene before writing (rs9275160 is r² 0.20 to 103's lead, a separate signal). When every Catalog association sits on the frailer allele, the disease line is `mech:cancer` with no trade-off.
- **127 CGAS (p.D452V)** (2026-11-16), tier D kept (seed D). Lessons: a familial linkage paper gives no variant-level test; its study entry is the one look-up it prints (Table 3's German MAFs), with the family finding in the test text. A MAF of ~4e-4 in ~1,300 people is one copy: derive the copies before reading "more frequent". A quote whose last word runs into the next token in PMC metadata fails the checker like one whose first does. A coding change on the MANE transcript is E1 (§4.2) even on a D row. Lead's D36 (2026-11-16): the X loci's validation direction stays unknown; 146 D; 115, 129, 142 go with the D32 markers.
- **117 GRIK2** (2026-11-16), tier D, row 136's shape. Lessons: when a paper's full text cannot be reached (Europe PMC 500, OUP 403; the tool renders no XML or HTML), the GWAS Catalog's record of that study gives the lead, allele, frequency and interval; quote it and say where the variant came from. A study must cite an article, never a database note (the model refuses). Europe PMC abstracts run section labels into the next word ("MethodsWe"), and a quote starting there fails the checker: start a word later. Deelen 2019 holds most of Broer's CHARGE cohorts (D19), so it never tests a Broer locus; Timmers does, by Deelen's 90th calibrations when Broer's APOE line is unread.
- **146 intergenic chr10** (2026-11-16), tier D from the seed's X, row 131's shape. Lessons: a Hsieh variant common in Europeans is tested by Deelen on the same scale, and a reference read of OR 1.5 fails it at power 1.00; run every branch (interval ends, CHS, 1000 Genomes) and say each lands on D, by the flag or by D31.11. D22.3's sparing turned on one Foote factor at two-sided 0.0502 against four the other way: put to the lead, default D. Check a written figure against its file line before committing a note (Pilling's attained-age β took the fathers' value at first; fixed before the commit). Report what each literature source actually answered (429, a timeout).
- **139 ZNF806** (2026-11-16), tier C (seed X), 152's shape with 111's validation reading. Lessons: a Hsieh table line can print fewer frequency columns than its header; say which figure is unknown rather than guess the column. A row's `phenotype` is at most six words (the model refuses more). A FinnGen line on a variant at 0.03 % in Finns still fills a cell (D35.1), named as fragile.
- **111 intergenic chr7** (2026-11-16), tier C (seed X). Lessons: the seed's X marks the three Hsieh loci (111, 139, 146) whose Table 4 validation OR sits on the other side of 1 from the discovery's, while the text calls every replicated locus direction-consistent and Table 4's other lines agree; the counted allele is unprinted, so the validation's direction is unknown, named, and it is not independent anyway (D19.1). Sent to the lead with options. The seed's tiers rank X below D (merge.py), which is why X and untiered loci came last: check `--left`'s list against PROGRESS when the locus_id sweep ends.
- **156 intergenic chr3** (2026-11-16), tier C kept, rows 123 and 152's shape. Lessons: a Hsieh row whose controls misfit gnomAD EAS but whose long-lived still sit below the reference stays C (D31.10 read, D31.11 not reached); run every reference branch (1000 Genomes EAS, CHS, Taiwan Biobank) and say which ones the controls fit: here all three fit and all put the long-lived below, so no branch moves the tier. Recompute the reference P with the reference's own sampling error before quoting it (0.0023 without, 0.0031 with). FinnGen has never been a study entry on any row: it goes into the tier cites and the prose as a database line; `loci check rows` calls an invented study_design malformed.
- **155 EMG1/LPCAT3/C1S** (2026-11-16), tier C kept (62f1f85). Lessons: a healthspan discovery with no mean factor for its scale has only APOE's calibration, so a Deelen contradiction under it sets no token (D26.3); still compute it and state the counterfactual (Timmers' independent pass would spare it, D25.1). A winner's-cursed OR from about 1,000 people is named in the prose, since it makes any look-up "powered".
- **154 (unnamed, rs7754015)** (2026-11-16), tier D from C, row 136's shape (52033b3). Lessons: an unnamed seed locus is filed as `<id>.yaml`. A variant missing from 1000 Genomes has no LD proxy at all: check Ensembl's population list and the CEU LD endpoint before saying a deposit is untested. Where a validation prints OR 1.00, its sign is hidden: take the β from its P and sign it the discovery's way, the conservative choice, and say so.
- **152 intergenic chr17** (2026-11-16), tier C kept under D31.13's Hsieh bullet (ae84d42). Lessons: when Hsieh's controls fit gnomAD EAS, the discovery is read as printed and the reference read is named as agreeing; look up every European deposit by GRCh37 position as well as rsID before writing `untested`.
- **151 EYS (intronic)** (2026-11-16), tier C from B (5389d8f). Lessons: a seed row with no PMID may rest on a preprint; find it by the rsID and the population, fetch it by its Europe PMC id (`loci fetch PPR…`), key the note by its DOI, and set the `preprint` flag (the study entry has no preprint field). A genome-wide call stated without figures is carried as the authors' statement, its size unknown, and every check that needs a number is named as unable to run. Read the paper's own within-sample looks (here the healthy agers) before the cells.
- **148 SLC9A2** (2026-11-16), tier C kept (452e85a). Lessons: when a PMC copy fails to render, ask `list_supplementary` and try the publisher's own PDF (Springer served the article and both supplements); an abstract is not the end. A paper that prints only −log10 P and a case MAF gives no effect to calibrate with, so every flag is unknown; read the cases against the fixed reference and give the range across the printed MAF's rounding. Quotes from a two-column PDF break at line-end hyphens, which the checker does not join: split the quote there. A PheWAS harm in the same paper's UK Biobank screen, signs recoded to the longer-life allele, is quoted harm for `tradeoff` (D18.1), named as uncorrected.
- **150 intergenic chr9** (2026-11-16), tier D from C, row 121's shape (a321af0, 22c1a80). Lessons: a Hsieh row whose controls misfit gnomAD EAS is read against the reference before D31.13's Hsieh C applies; say why the row departs from that bullet, and give the read across Hsieh's OR interval, not at the point alone (here P 0.0061 to 0.68). Under D31.10 the variant carries the read effect with its own reference-read study entry. Name each misfit test and put Fisher's exact beside it. Never solve a sample's frequencies on an assumption the paper does not print (the validation's controls), and check a derived count against the paper's own (844, not 218). "Untested" by frequency alone still needs the look recorded: run the deposit fetches and say none holds a line.
- **147 KIF13B** (2026-11-16), tier D from C, row 34's shape (63bb4de, 50bb638). Lessons: find the sibling from the same table before choosing a shape (34 came from Deelen's 99th list, as 147 does; 136 is a 90th row). A Pilling both-parents test of a Deelen 99th line runs 6.22 then about 1.97 (D31.4); check the conversion's direction on Pilling's own APOE line (1.87). A sex stratum of the failing scan nominal the discovery's way is inside the failing sample (D30.11), and the row says so. State the parental validation at half and at full effect. When a release line fills a D row's cell `+`, ask whether it should also be D25.1's pass, rather than leave that to the reader.
- **140 FLCN** (2026-11-16), tier C kept, row 124's shape (8dfc730 and the correction). Lessons: a Kolbe variant at 0.3 % is in the biobank deposits, so read them all; Park's swapped columns put T with more deaths in women (P 0.0011), an independent look against that is unpowered (0.19) and so sets no flag, but goes to the lead for the cell. Give a calibrated test on both the printed and the reference OR (here power 0.76 against 0.39). Compare the deposit's own allele frequency with gnomAD's: UK Biobank's imputed 0.18 % against 0.32 % (and IHH's 0.15 % against 0.29 %) is unexplained, and either reading moves something. Take window distances on the build the source prints (Wright is GRCh37). Read the effect allele's own VEP line whole, never a neighbouring allele's.
- **138 MUC5B/MUC5AC** (2026-11-16), tier C kept (417c8b0, 7c94f70). Lessons: R-TIER-4 decides a sub-genome-wide discovery before any look-up does; read the rule first and spare the lead a tier question. A paper's own look-up printed in its supplement is an article study, not a release line; where the extraction garbles a printed P, quote what survives and name the release's figure as the fixer. A keyword grep over credible-set traits is not "read whole": list every trait. A pleiotropy token needs its own quote, and a direction from Open Targets' β is settled on the catalogue's line that names the effect allele (two COVID-19 signs disagreed; the '?' line is set aside). Carry the variant on the longer-lived allele (§6.2; `unharmonised` otherwise), and check PROTECT:ABSENCE_OF_RISK whenever a genome-wide disease set sits at the lead. Cite a rule only after reading it whole: D31.12 is the APOE calibration toward Park's scale, not a bar on APOE-only flags (that is D26.3), and D31.3, not D30.17, makes UK Biobank's parents dependent on a UK Biobank discovery. An empty Ensembl LD answer counts only with HTTP 200 and `[]` seen.
- **Batch thirteen's corrections, D34.10 to D34.15** (2026-11-16; rows 136, 131, 137, 122, 123, 121, 107, 120, 124, 125, 126, 96, one commit each, plus 1558f53 and 0f11c1e). Lessons: when one per-allele SNP's reference group mixes versions (rs7412's T against C carriers, ε4 included), solve each version against the reference jointly from the per-allele effects and the allele frequencies, and say every pair figure is derived, with the frequency source and Hardy–Weinberg; run any pair check (D34.3) on the same derivation. Where a failing sample prints the replicating sample's own SNP, give the heterogeneity P and the failing sample's power at the replication's size; a P near 1 fixes no SE, so borrow one from a same-frequency line of the same table and show both. A replication's genome-wide P may be a meta-analysis's: say so and give each set's. An r² that clears 0.8 narrowly is cited in every panel read, the pooled one included. A cite must say what the claim says: a link to another module cites that module's registry record (db-justdnaregistry-0.31.0), not a paper both happen to use. A sentence of the form "the others match within N %" is checked by the back-solved frequency, not the band (121 sits at 6 % yet on the genomes). A "returned nothing" look gets a note line with a control lookup that answered, so `untested` shows its look. Replace stale figures by sweep, not by anchor.
- **137 intergenic chr5** (2026-11-15; a4196a8 and the correction), tier D from C, rows 122 and 131's shape. Lessons: cite D34.9 on every Hsieh row whose looks split, with the one-sided figures; never use row 18's 0.05 to 0.14 as a threshold (D34.13). A nominal Foote factor against the discovery fills healthspan − even on a D row (D34.13, D31.4). Quote every deposit line the prose counts: loop the notes script over Pilling's four and Foote's seven files (notes137b.py does it). Never write 'agrees' for a reference figure without its test (Taiwan Biobank: P 0.014). Give the fit across the printed OR's interval on every Hsieh row. An empty pairwise LD answer reads as r² under 0.05 only when both SNPs are in the CEU panel: check the partner's CEU frequency. Foote's factors: 1 limited social support, 2 unhealthy lifestyle, 3 multimorbidity, 4 metabolic, 5 poorer cognition, 6 disability (046 the general factor).
- **136 RDH5** (2026-11-15; 394ad8c and the correction), tier D from C, row 26's shape. Lessons: run the literature search for every row before writing its sentence, never copy a template's (the advisor caught a sentence carried from row 26). Read Wright's S8 and S9 windows on every row: they list lines at P under 0.003 only, so a lead with no line is unknown above that cut, not null, and a nearby line needs its pairwise r² before it counts (131 and 136 each had lines that tag nothing). Deelen's Table 3 parental-lifespan line is Timmers 2019's own summary statistic: tell it once, as Timmers'. LifeGen shares cohorts with Deelen's discovery (Rotterdam), so Timmers is not independent of it. State a flag's floor on the scale the row argues from (half the effect for a parent's genotype). `phenotype_class` has no PARENTAL_LONGEVITY: a parental percentile test is EXTREME_SURVIVAL_CC, as row 26.
- **131 NUAK1** (2026-11-15; 9fe3306 and the correction), tier D from C, default put to the lead against C by D22.3. Lessons: when a Hsieh discovery's controls misfit the reference, script the read across the printed OR's interval as row 123 does; the reference read can lapse at the bound (here P 0.077) while the printed contrast, like Deelen's own design, still fails Deelen; say which scale is the conservative one. Before citing D22.3 for D, check which way the look-ups lean: D22.3 spares a null whose look-ups lean the discovery's way. Name a Foote factor from its deposit's meta file (GCST90624048 is factor 2, unhealthy lifestyle), not from file order. Quote every deposit line the prose counts (Pilling's four scans). Hsieh's table headers carry a no-break space before 'years': stop a quote before it. Run `date -u` before writing a curated date. In this shared clone another seat's push can publish my local commits (fbdf589 went out with 126's first text): push corrections promptly.
- **D34.5–7 unit and 126 FOCAD** (2026-11-15; bf0cca3, fbdf589 and the follow-up). Lessons: when a paper's rare rows each fit the reference but pool to a misfit (Kolbe: 1 control copy against 8.3, P 0.0024; 2 against 8.8 with 126's), D34.7 reads every rare row of the paper against the reference: the variant carries the OR against gnomAD, a second study entry the derived test, the exceptional-survival cell from it, the printed OR named. Back-solve a paper's printed reference OR to see which gnomAD figure it used (Kolbe's 126 used the genomes, the others the exomes) before carrying it. After a re-read, rewrite the genotype texts too: they must tell the comparison the row now reads, not the disowned control contrast. Lead each derived test with the read effect, the printed one in brackets. Give per-sex reference figures, not just copy counts.
- **125 PRAC2** (2026-11-15), tier C kept (ecb81c8, 7e23342). Lessons: read every gnomAD population before calling a variant rare (0.047 % in Europeans, 1.7 % in Africans), and qualify the genotype texts to the ancestry. For an indel in a run, confirm the VCF anchor base with Ensembl's sequence endpoint (`/sequence/region/human/CHR:A..B:1`), since the strict build compares `ref`; Ensembl right-normalises, a VCF left-normalises. Check the MANE consequence before repeating a paper's 'frameshift': here it is a 5′ UTR change on MANE. Quote the paper's calling filters (missingness, joint calling) before reading a control count of zero as a call. Per-row fits can hide a paper-level shortfall: pool the controls across a paper's rows (Kolbe: 1 copy against 8.3 expected, P 0.0024 over 120, 124, 125). Run `paper_citations` for the citing papers on every row rather than reusing another row's run. Start every full quote check with `run_in_background`, never a shell `&`, so the harness wakes on it.
- **124 RPS6** (2026-11-15), tier C kept, row 120's shape (24f9bd8, f75deb9). Lessons: a valid flat line fills a cell with 0 even short of power, a database release line included (D34.5, overturning this entry's first text, which said untested); untested is D31.8's case only. The release line still neither replicates nor sets D (D30.12). Split a Kolbe hit by sex from the printed percentages and q24's ratios (long-lived 2.7:1 women to men, controls 1:1.4): RPS6's excess is about 5 copies in 336 men against 2 in 909 women, as IHH's (row 121) is about 7 of 8 in men; check 125 and 126 the same way and tell the lead if it holds paper-wide (no token). Prefer the exact Poisson over a Wald OR on a handful of copies. A calibrated heterogeneity P counts the discovery's own error, not only the look-up's (0.011 became 0.039). Read Wright's S8 and S9 windows for every row (here 9.5 kb away, uninformative by frequency), and name both Deelen windows. `sent()` folds a thin space (U+2009) into a plain one, which the quote checker does not; stop a quote before a thin-spaced P value. Owed, not in messages only: the D34.1 sweep at next touch (any flagged row whose flag rests on a sample with an independent genome-wide pass in its own ancestry and class; 18 and 74 keep theirs), reported in one message; 151 joins the queue in its seed order (the lead, 640494185).
- **96 APOE** (2026-11-15), tier A kept, the first row in D33's pair format (943ad2a, 615e7fc). Lessons: a pair result has no study, so every figure in a pair's text must be either quoted or said as derived; per-allele ORs (each SNP's allele against the other two ε versions together) are not pair-against-ε3/ε3 effects, and the ε2 OR's reference includes ε4. Never write a lifetime-risk sentence from case-control odds, nor a share of cases without computing it (ε3/ε3 is about a third of Alzheimer's cases on Belloy's odds, not most). Read every age table a paper prints (Hsieh's 85+, 90+ and 95+ lines differ), and script each power and heterogeneity figure before writing it. Look up the r² in the ancestry of the study that used a proxy (rs2075650 is 0.55 in CEU but 0.81 in CHB, which made Liu 2021 a counted replication). A seed's "proxies" can be independent leads in another paper (Rosoff's rs405509 and rs449647): pull the pairwise LD before writing any ld_proxy_of. A subset quote check on whole large notes runs past 15 minutes; check trimmed copies holding only the new readings (the 'malformed depth' line it then prints is the trim's artefact). `loci fetch-supp` writes nothing for an empty LD answer, so an empty pair cannot be cited. Tool gaps: `check rows` still warns 'incomplete' on a pair's variants, which D33 says carry no genotypes; the export leaves rs429358 and rs7412 out of variants.csv, so their 13 studies are orphans in 0.8.
- **122 LOC105377527, 123 intergenic chr1** (2026-11-15), D and C (386ff1a, 81e3eb8, then the correction). Lessons: when a seed rsID resolves in Ensembl to a different variant from the paper's alleles, look the position up in FinnGen and the deposits, which may hold the real variant under other IDs, and carry the current ID (row 47's way). Read the APOE line from the same age table as the discovery (Hsieh's 95-and-over is S6, not S5). Ensembl's pairwise LD call may return nothing for an indel where a window query around the SNV partner finds it. Never cite another variant's absence lines for an absence; an absence needs no quote. A covariate-adjusted OR solved as allelic carries its interval: give the misfit and the read across it. Every nearby reference branch is computed and named, even off the fixed one.
- **121 IHH** (2026-11-15), tier D from C (52cd493, then the correction), row 109's shape (D31.11). Lessons: before calling controls misfit, test them against every sequenced reference near the sample and name the ones that soften it (here the Finns and UK Biobank's imputed dosage), saying why each is or is not the match. A claim about what a reference contains (UK Biobank in gnomAD's genomes) needs its own quote or is said as not read. A D row whose discovery is set aside carries the read line in its variant block (the paper's OR against gnomAD), not the disowned case-control OR. When a sex split is printed, give all four arms with their P, never only the side that supports the reading. Keep the citing-papers sentence on every row from the same paper.
- **120 SIK3** (2026-11-15), tier C kept (16c4076, then the correction), a rare missense whose controls fit gnomAD, so read as printed (107's D31.10 not met). Lessons: ask VEP for `canonical=1;mane=1` before naming a residue: the first transcript listed is not the canonical one (752 against the MANE 800). Sort a deposit window by its P column and read the top of each deposit separately, never the second line as the first. A gnomAD copy count does not prove a variant germline (clonal-haematopoiesis hotspots reach gnomAD too); for a rare coding hit in a blood-derived exome, check whether the gene is a clonal-haematopoiesis driver and say the somatic share is unknown when no allele fraction is printed. When a small look-up is read against a reference, read both its arms there: here the reference both passes the long-lived nominally and falls short of the discovery's size, and the conditional test on the look-up's own copies is the reading D31.10 leaves standing. For rare-count heterogeneity, use the exact test conditional on the total copies, not a Wald on Haldane-corrected cells. To file at idle: `fetch-supp` cannot render Europe PMC's preprint full-text XML (`.xml` and `.html` names both refused), so a bioRxiv preprint that refuses scripted fetches (403) has no cacheable copy.
- **118** (2026-11-15), tier C kept (768cee6, then the correction), a rare variant untested by every powered sample. Lessons: read a paper's replication Methods before naming its columns (UKB-F is fathers); compute every power and P the row prints, in a command, before writing it; a mega-analysis's pooled controls are the wrong reference when the paper splits by ancestry: read each group against a reference near it, and count copies before saying a group holds most of a signal; retry a 429 before writing 'could not be listed'.
- **135 HLA-DRB1*15:01 tag** (2026-11-15), tier C from B (5f64f03, then the correction). Lessons: for an HLA allele, search the literature by the allele's name as well as the tag rsID; a mechanism needs a route shown (D25.7), so an HLA row is general ageing with mech:autoimmune unless one is; a sex token needs more than the stratum a scan picked (compute the difference, read the other samples); a pass and a failure in one biobank cannot both stand, so say which; pair-check Wright lines past 250 kb on a long haplotype; quote an Ensembl line under db-ensembl-116, never inside another source's note (the checker reads each note's own cache).
- **134** (2026-11-14), tier D from B (eeb71bf, then the correction), row 98's shape (D30.17), not D30.3's B: a lifespan pass inside the discovery's biobank is no independent pass. Lessons: read the latest ruling on a shape (98 after 103's D30.3) before tiering; run the literature search before writing that it found nothing; Open Targets' set-level `beta` and P are the set's lead's, so ask `locus(variantIds){rows{beta pValueMantissa pValueExponent}}` for the queried variant's own; query the set's QTL colocalisation before naming an effector (L2G FGFR2, coloc WDR11: E3); Ensembl's LD window is centred, so pair-check lines past 250 kb.
- **130 HLA-B*57:01 tag** (2026-11-14), tier D from B (c34206b, a3059b1), D30.11. Lessons: a case-control discovery (centenarian or percentile OR) against Timmers is never 'no conversion': D25.3 names the two calibrations, and Deelen's 99th APOE line (pmid-31413261#q250, factor 6.22 over Timmers' q90) is the factor for a centenarian or 99th-percentile scale; compute both through a script before choosing C; a pass inside the failing sample (Pilling in Timmers) is no independent pass; read an outcome cell from the whole of a study, not one stratum (Pilling's mothers alone are not a lifespan +); a catalog allele printed on the other strand is harmonised by its risk frequency; Zenin's columns are EA, RA, EAF, beta, se, Z, -log10 P (108's P was the Z); fetch the LD window for every lead and grep proxies in Foote, Rosoff and Wright; some Foote windows come back header-only, say unread.
- **108 POM121C** (2026-11-14), tier B kept (369d791, 47e8f9a), row 101's shape (D28.7); row 3 made descriptive (881bab3). Lessons: build an Open Targets id from Ensembl's reference allele (or FinnGen's ref) and, on `variant null`, try the reverse before writing 'no record' (108's G_A read nothing; 5, 90 and 100 checked both ways and stand); Foote's deposits are GRCh37, grep the GRCh37 position; Wright's Table 9 keeps the position in column 3, Table 8 in column 5, so list both; grep proxies down to r² 0.5 and name the weak ones; Timmers' Figure 4 'R2' column is a copy of Freq1, take r² from Ensembl (101's 0.83 happens to match, 0.837; rows 25, 51, 59 and 103 to check at their next touch); a FinnGen test rests on D30.12, never on a hundredth of D21's power; a trade-off row is descriptive (§4.2), and modifiable through weight needs a source showing the lifespan effect runs through weight, not a small BMI association; a rule read in a row (a flipped band) is cited to that row, not to a decision number guessed.
- **3 PCSK9 R46L** (2026-11-14), tier C from B (54f4353, f1d11a2), row 8's shape (D30.4); `preventable` on a C row, R-RARE-2 against R-TIER-4 and the abstract fetch cut at "<" put to the lead. Lessons: scan the whole cached window in Timmers and Pilling for the strongest line before writing a row (nothing suggestive here, but it must be said); list Wright's window without `head` (it cut at ten lines) and, where Ensembl returns no pair, bound r² from the two frequencies (p(1-q)/(q(1-p)) for p < q) rather than writing "no tag"; read a seed track's trade-off source before dropping it (Schmidt 2017's PCSK9 MR, R46L driving the score); a per-allele test of an allele-score MR uses the variant's measured LDL effect from a source that prints it, and a combined estimate that includes UK Biobank is not an outside test; a claim like "loss-of-function" needs its own quote; when `loci fetch` truncates an abstract, fetch PubMed's efetch text as a supplement and read at depth `supplement`; a YAML title holding a colon is quoted; a quote may not start glued to a heading or end before a citation number.
- **101 GBX2/ASB18** (2026-11-14), tier B kept (be79a9f, 1408695), row 59's shape (D28.7). Lessons: LD-check every Wright S8/S9 line the window grep prints, not the first (the second, rs6753712, was the r² 0.84 tag); S8's positive β is the longer-lived (q31's note); a Bayesian-call row codes two Timmers entries (conventional suggestive, Bayes-factor significant), as 59; age stays UNKNOWN on a null moderator when a band flips sign or the mothers' bands are unread; run D21 numbers through a script every time; say 'unread' when a deposit's window returns nothing.
- **100 PARVB** (2026-11-14), tier D from B (f52fcc5, f449ce1), row 60's shape (D28.13: Pilling 2016's authors set the mothers' hit aside). Lessons: never write a lookup's result before running it (the literature search, Wright's window, Rosoff and Foote coverage were written from habit and caught by the advisor); for a lead with no Deelen line, pull Ensembl's LD window (`/ld/human/RS/1000GENOMES:phase_3:CEU?r2=0.3;window_size=500`) and grep any proxy before writing 'untested'; Pilling 2016's own APOE line (Supplementary Table 4, q17) calibrates its mothers' and top-1 % scales against LifeGen (factor about 5.8 for mothers, 46 for the top 1 %), the mean factor undefined, so its flags stay unknown (D26.3); exceptional survival is untested when the overfit discovery is the only test (D29.4).
- **99 CHRNA4 and batch ten's corrections** (2026-11-14): 99 tier B (0337e86, 06cc31b); 88-98 corrected one commit each per the lead's read (D30.16-18), 98's cells 0 (D30.17). Lessons: Timmers' summary `beta1` is already per self, so never double a calibrated expectation for FinnGen; Pilling's both-parents results convert to Timmers' sheet at about 1.97, the fathers' at 2.287. FinnGen columns are pval, mlogp, beta, sebeta, af_alt: read the header, not the position (97's P and frequency were swapped). D30.10's misfit P is a Fisher test against gnomAD's own counts in the matching population (NFE for French or Danish, ASJ for LGP). D30.2's conditional is stepwise (COJO-like), with the range of other readings reported. A colocalisation belonging to a multivariate anchor without a lifespan component does not carry D30.9. A D row: no context token describing the effect (D30.15), no + from the discovery's biobank (D30.17). A trade-off needs a quote tying the longer-lived allele to a harm; a behaviour measure going its way is not enough when the diseases run the other way (D26.4). A not-counted proxy line is `not_significant` with `proxy_rsid`. Conclusions claim nothing unread (no 'not smoking removes it' without a smoking-stratified estimate).
- **98 NOL4L** (2026-11-14), tier D from B (11cc477 and the correction), row 86's shape; D or B and its outcome cells put to the lead. Lessons: for a Zenin lead, read Supplementary Data 5's five replication cohorts and Data 7's components (own death, parents' death) before anything; for a Rosoff lead, quote Supplementary Tables 6 and 7 at the lead (Table 7 carries the frailty input, reverse coded, and a Timmers 2020 multivariate look sits in the GWAS Catalog); on a D row other studies can fill outcome cells (86's Park), so read them by letter. A healthspan row's trait is EFO_0009762. Zenin's Table 2 spans about 25 cached lines per SNP.
- **97 C20orf187** (2026-11-14), tier D from B (bb00ccb and the correction), D25.1: Pilling's fathers' hit fails AncestryDNA's fathers at an r² 0.92 tag (Wright's Table 3 'Not Replicated'), no independent pass. Also 94 to D (D30.11) and 95's FinnGen per-self and tradeoff (D30.12-13), ada5898. Lessons: Pilling's Table 2 columns are attained age, age at death, both parents top 10 %, mothers, fathers; there is no top 1 % scan (GCST006698 is the top 10 %): read the header before naming a column. For any Pilling sex-only lead, read Wright's Table 3 'Not Replicated' block and S Table 9 at its tag first: the AncestryDNA arm against Pilling's own UK arm is a one-scale D21 test. Count QTL colocalisations per gene at H4 ≥ 0.8 from the whole list before D24. A D row's Foote factor scores nothing (multivariate, as 86). APOE (96) waits on D2 (PROGRESS's order), lookups cached; D30.14 was withdrawn.
- **95 EGLN2 .. CYP2A6** (2026-11-14), tier B kept (01982d7 and the correction), row 79's shape without its replication; FinnGen's scale and the mechanism put to the lead. Lessons: print every colocalisation and count by category and sign before naming a mechanism (the first listing stopped at 89 of 124 and lipids outnumbered the lung sets); a smoking route where the longer-lived allele smokes longer is not row 80's `modifiable`. Test FinnGen for D21 even when no Deelen calibration is involved: a Pilling discovery sits on Timmers' Figure 2 sheet already, and the per-self against per-parent scale decides the flag (0.82 against 0.36 power here). Pilling's sex-only blocks are Table 2 (Table 3 is the 1e-8 to 1e-5 list). Don't append notes while a quote check runs; wait for it. A row file's name comes from `models.row_file` (`95-EGLN2_.._CYP2A6.yaml`). A script variable named `R` shadows the notes helper's repo path.
- **94 CEP89** (2026-11-14), tier C kept with replication_failed (99c0912 and the correction), row 45's shape short of its D; whether Pilling's pass counts while it sits inside Timmers, the failing sample, put to the lead. Lessons: before writing "no line" for FinnGen, grep the cached window for the discovery's own neighbours (lift by the lead's GRCh37-GRCh38 offset) and read one at r² ≥ 0.8 (D29.3); it is the only look outside both Deelen and UK Biobank. A D25.1 exception sample must sit outside the flagging sample as well as the discovery (74's did; Pilling inside Timmers does not obviously). Cite the APOE calibration as pmid-31413261#q82 against pmid-30642433#q90 (Timmers'), never Deelen's q90. A context token borrowed from a sibling row needs its own ground restated (45's East-Asian rarity did not hold here). Pilling's attained-age studies are `parental_lifespan_cox`, and a variant's `phenotype` is at most six words.
- **92 FBXO15** (2026-11-14), tier C from B (eb835f1, daae90f), row 77's shape (R-TIER-2, D30.5), the LGP call put to the lead. Lessons: a NECS rare lead's LGP null gets D21's numbers on crude log odds ratios from the printed frequencies (no conversion), over the rounding range, before it is named and not counted; D30.5 settled a 25-fold control misfit, so a smaller one is a question, not an analogy. Check LGP's control frequency against gnomAD's Ashkenazi line, and NECS's against gnomAD's non-Finnish one. At a 1000-Genomes-common, gnomAD-rare SNP, Deelen holds indels beside it at the common frequency (rows 19 and 92), not the SNP. A deposit window that returns exactly 400 lines: check the last position and the density near the lead before calling the lead absent. An empty LD endpoint answer renders to no text and is not cached: say so in the note. Fetch template: `f92.sh` (Foote's seven deposits included).
- **91 MC4R** (2026-11-14), tier C kept (5e24bc8, 211f7e8), row 83's shape short of its B: Foote's disability factor genome-wide at the proxy rs476828, but Deelen's 99th-percentile line (P 0.0079), the only co-occurring lifespan candidate, falls to one-sided 0.09-0.16 conditioned jointly on the window's thirteen stronger lines (D30.2), though about 0.03 on the peak alone. Lessons: D30.2's joint conditioning takes one line per frequency class among the stronger lines, not the top few by P (a block at one position can hold several haplotypes); run it on all 503 Europeans as well as CEU, by haplotypes and by dosages (`condn2.py CACHE eur|ceu hap|dos LEAD:EA:beta:se ...`): 99 people put an error of about 0.1 on r, and Ensembl's own LD r² can differ from the phased one (0.090 against 0.060 here). Timmers' deposit can hold no rsID line over a whole region, only one-arm `chr:pos` lines ('?+', n about 302,000): grep the window by rsID before reading it as the two-arm meta, and place the arm by scaling row 90's full and LifeGen-only SEs (q345, q346). Open Targets' variant query pages at 200: the fetch template must page every `credibleSets` count above 200 before any summary (200 of 597 were read first, again), and `sets.py`'s accession pattern names non-ageing sets (CRP, diabetes) among 'ageing-named'. Foote deposits can return the header alone for a window: say unread, not empty. Write `effect allele frequency` from the frequency column, not the P beside it (FinnGen's af_alt 0.185, not 0.24). D30.9 at a multivariate anchor follows 82 (its colocalisations hang on Timmers 2020's set).
- **90 MC2R** (2026-11-13), tier B kept (11b72dc and the correction), row 68's shape. Lessons: for any Pilling 2017 locus, grep Timmers' Figure 2 source data (`pmid-30642433.supp-elife-39856-fig2-data1-v2.xlsx.txt`) by rsID and gene first: it holds LifeGen-without-UK-Biobank replications of Pilling's leads, its P one-sided; a power below 0.8 on the sheet's own scale is neither a pass nor a flag. Run the rsID literature search before writing that nothing else tested the lead. Pilling's q36 caveat is for variants under 1 %, not 4.7 %. A note's reading heading takes one depth (`full_text` or `supplement`), never both, or the whole note goes malformed and every row citing it reads `no_note`.
- **89 FN3KRP** (2026-11-13), tier D from C (88a9f60, 5e198c3), D26.8: Torres 2021's exome-chip hit (P 7.4e-7) failed its own French and Danish replications, red flags on the discovery's own case-control scale (no conversion needed). Lessons: read Wright's tables before calling no independent pass (a viability line confirms only); a cohort meta-analysis (Deelen) can hold the discovery's replication cohorts (CEPH, Danish), so it is not independent; the variant cell carries the longer-lived allele (C, OR 1.28 derived) or `check rows` counts it unharmonised; pull every quote with `line()` or verify with a whitespace-collapsed match before committing; `age_threshold_case_control` for 90+ cases, `centenarian_case_control` only for centenarians.
- **D30 batch** (2026-11-13, c5f4ea0 to dfb21f9; sweeps 64a27e3, 89e7890). The D30.1 test: meta of the two printed Table 9 arms with AncestryDNA at z = 0, deflated by (z_full/z_printed)², counted only below 2.5e-3 (script `sweep301.py` pattern: UK arm needs about P 1e-4). D30.2's conditional: signed haplotype correlations from 1000 Genomes CEU genotype records (`genotypes-*.json`), z_cond = (z_L − w·z_p)/sqrt(1 − w·r_L) with w = R_pp⁻¹ r_L; no numpy in the env, solve 2x2 by hand. D29.11: a multivariate or healthspan discovery's red flag is unknown (scaled from Timmers, name the numbers only). D30.6: PROTECT:ABSENCE_OF_RISK needs a genome-wide disease association or a colocalising disease set; near 50 % splits get no PROTECT token. D30.9: acting through weight needs the lifespan signal to share the weight signal. Pilling's both-parents SE equals the fathers', not fathers/√2. A row read long ago (81) can lack GWAS colocalisations: read them (`colocalisation(studyTypes:[gwas])`), and the sign column betaRatioSignAverage is relative to the lifespan β. Rows 18 and 43 had been read over all pages; 63's 845 sets now too. Pending: **103** at its next touch (D30.3): Timmers at 103 conditioned on row 38's lead, phase and both errors; one-sided ≥ 0.05 D, below B with replication_failed.
- **88 B4GALNT2P1** (2026-11-13), tier B (6e70ae8, 685821d, d1e0307), mvAge novel with Timmers co-occurring; descriptive under D30.9. Lessons: phase the lead against every distinct set lead before saying "no harm on its side" (eight phased here, plus one separate signal at r² 0.05); Open Targets' rsID for a variant id comes from `variant(variantId){rsIds}` when Ensembl's overlap misses it.
- **87 DHX58** (2026-11-13), tier B kept (5a0714c, 96de2ba), row 52's shape (mvAge genome-wide, Timmers co-occurring at 3.9e-7). Lessons: Rosoff's "No (Lifespan)" means an input's locus within 1 Mb, so read Timmers 1 Mb either side before writing "genome-wide only in mvAge" (here rs1011157, BECN1, P 3.6e-8 at r² 0.28, a separate signal offered to the scout); check LD from the lead to any stronger Timmers peak before resting E1 on a coding lead. Foote's deposits are GRCh37 like Park's and Deelen's (a GRCh38 window cost a refetch). Count the digits in a position regex: `17_40[0-9]{5}` is 4.0 Mb, not 40 Mb (cost two Timmers reads). Open Targets' `credibleSets(regions:...)` returns 0 even for a set known to be there: not a region search; say unknown. Rosoff's ST07 PhenoAge header runs one column ahead in every row (Beta, P, n). Zenin's `p_value` is the printed P; genomic control goes in the test text.
- **86 DEF8** (2026-11-13), tier D from B (fb0ba06, 6429863), row 26's shape on a healthspan anchor: Zenin's own replication flat (its European cohort P 0.69 at power 0.99, heterogeneity P 0.0023). Lessons: read Zenin's Table 2 replication column (and Supplementary Data 5's per-cohort columns, the first the Europeans) before anything else at a Zenin locus; a healthspan-on-healthspan failure needs no calibration, so D21 decides on one scale. D16 names 86 and alone would give C, as 103 stands; put to the lead (D default). On a D row read each lifespan look one-sided against the discovery's allele too (Park 0.042 made lifespan `−`, D28.3). Phase a proxy against the lead from Ensembl's 1000 Genomes genotype records (`genotypes=1`, CEU list from `info/variation/populations`), not from frequencies. Foote's deposits take about ten minutes each: start them first.
- **76 PROX2** (2026-11-13), tier B with `replication_failed`, row 6's shape: two powered failures (LifeGen b, Deelen's 90th under both factors) against one independent one-sided pass (AncestryDNA fathers at an r² 0.97 proxy). Lessons: Timmers' Figure 2 sample b line is the first look for any Pilling lead; Wright's Table 9 fathers' window can hold many SNPs, read only the lead's tag; Ensembl's variation endpoint can return 503 once, a retry answers.
- **75 unnamed, KLF12** (2026-11-12), tier C on the repeat (D29.17: a row is tiered on its lead's own evidence; an overfit line at the locus sets nothing, so it cannot make the lead D). The seed's lead is not the excluded line. A track-G locus can carry two Open Targets sets, and the seed's lead may be the weaker one; read each rsID's set before assuming a ruling written for the locus fits its lead. Ensembl's LD endpoint returns nothing for a multi-allelic repeat (`fetch-supp` reports "rendered to no text"), so neighbours are read for direction only. Zenin's deposit is fetched by rsID (`^(rs…)\b`); a position regex matched nothing in either separator, so do not look it up by position. D25.6 is for a second signal with no seed id; two seed rsIDs at one locus both stay in the row. FinnGen labels the repeat by another rsID (rs573195248); match it by position and alleles.
- **74 (intergenic)** (2026-11-12), tier B kept with `replication_failed`, row 37's shape with a powered failure. Lessons: Wright's Table 9 UK arm for a mothers' locus can be Pilling's own line digit for digit (T, Martingale, positive shorter): orient the betas by matching that line, not by the 'printed allele is the other one' habit of rows 29, 37 and 42 (the lead caught it). `sex_specific` needs a test of the sexes' difference (D29.16): Pilling's mothers' and fathers' deposits are GCST006696 and GCST006701 (fathers' age at death GCST006700, mothers' GCST006699), one line each by rsID. a seed locus named "(intergenic)" is filed as `74-intergenic.yaml` with `locus_name: "(intergenic)"` exactly (`check rows` calls a cytoband name misnamed; row 32's seed name carried its band). Wright's Supplementary Table 9 reaches Pilling's mothers' loci by an r² 1.0 neighbour even when Table 3 names none: scan Table 9 within 1 Mb of the lead. A one-table heterogeneity P between Wright's two arms needs no D25.3 calibration. Timmers' Figure 5 sheets carry the lead (13q21.31) even where its summary-statistics row is the only other line; the moderator Q, not the P, is the legend's bar.
- **73 KL (KL-VS)** (2026-11-12), tier C kept, a v1 candidate locus whose claim is a genotype model. Lessons: a per-allele summary statistic reads a heterozygote contrast only in part (slope = 0.68 of the heterozygote log OR plus 0.16 of the homozygote's at G 0.16, genotype-weighted), so a flat GWAS line does not refute an overdominant claim unless the discovery's own model, with its SE, predicts a flag; here it does not (heterogeneity P 0.19). Europe PMC's fullTextXML answers 500 for PMC records outside its open subset (PMC117395, PMC7154955): Arking 2002 and Belloy 2020 stay abstract-only. A cached abstract can lose text between a "<" and a ">" (Arking 2005's "P<0.01 ... >=79"): do not quote across it. Revelas' abstract runs "males).Conclusion" with no space: a sentence splitter overshoots, so read every quote. R-LEGACY-1 binds a v1 rsID at C or D to neutral genotypes, against R-ANIMAL-5's "scored as a heterozygote-specific modifier"; neutral taken, asked. rs9527025 (v1 row 414) is the same haplotype and is named in prose only.
- **72 ANKRD20A9P** (2026-11-12), tier D from B, row 48's paper. D22.3 with D21's flag from Timmers' own Figure 2 look-up at a proxy (rs113946246), D26.14 (Liu 2021's QC line) the other ground, put to the lead. Advisor's read: Liu's "dbSNP G = 0" is not wrong, it is ALFA's: one record holds ALFA samples with no G and 1000 Genomes at twice ALFA's European frequency; a frequency that depends on the source is itself a sign of a hard call, so name the source of every reference frequency. Lessons: a tri-allelic lead is missing from deposits that drop multi-allelic sites (Deelen), so read a positional window (a positive control) and judge nearby lines by LD (the window's partner list), not by allele frequency, which is unsafe across samples here; LifeGen can hold a LifeGen-only line under a chr:pos id ('13:19440123_C_G', '?+') when the rsID is missing; Liu's sentences carry non-breaking spaces around '=', so match with \s.
- **70 FGD6** (2026-11-12), tier B kept (seed B), row 27's shape: Timmers 2020's MANOVA (rs12830425, P 8e-9) with Timmers 2019 co-occurring (G longer, 1.8e-5). The first row with animal support: R-ANIMAL tokens as flags only, cited to Bou Sleiman 2022, whose full text came from PMC's BioC JSON through `fetch-supp` (Europe PMC gives the abstract only), so its note is at depth supplement; no `model_organism` study (no §4.5 class fits a mouse or a worm), put to the lead. Wright's AncestryDNA fathers flat at the tag rs11107904 against a strong UK arm: D21's red flag on the two arms' one printed scale, put to the lead, who chose unknown (D29.11: a co-occurring lifespan arm is not a multivariate discovery's own effect, as D29.1 at 63; no token). A `tradeoff` row needs a `negatives` text on its variant (the check refuses it without). The E-level reads Open Targets (L2G, QTL colocalisation); a paper's SMR or a TWAS on a sub-genome-wide signal goes in prose, as at 20, 21, 57. Advisor's read: an Open Targets colocalisation query that names no study type returns GWAS only; ask with `studyTypes:[eqtl,sqtl,tuqtl,pqtl,sceqtl,scsqtl,sctuqtl,scpqtl]` (row 20's query) before saying no QTL colocalises (here 13 at H4 ≥ 0.8, FGD6 8, VEZT 4: E3 by D24 rather than by absence). Lessons: the seed's position for this locus is GRCh38 (12:95,187,042), not GRCh37: check the build before building a positional filter; Ensembl's LD window lines put fields in varying order, so parse each line by name, not by column; phase another trait's set through its lead's frequency (the set leads' alt alleles at about 0.07, as G) when the window holds it.
- **69 PRPF40B** (2026-11-12), tier B kept (seed B), row 40's shape: mvAge (rs55686423, A −0.0100, P 3.45e-8) with Timmers co-occurring (T longer, 7.3e-6) and Wright's AncestryDNA fathers at the tag rs11169081 (r² 0.83-0.88) as the independent nominal replication (raw 0.028, GC about 0.044). The lead itself leads smoking initiation (Saunders 2022, T lower, 1e-16): Advisor's read: healthspan rests on mvAge's frailty-index input (D23), Zenin short; the haplotype is wide (about 50 SNPs at r² ≥ 0.8 in EUR), so phase the earlier GWAS through Ensembl's LD window: blood pressure (rs7977389, r² 0.82, T lower) and cognition (rs17123764) ride with the lead, giving mech:cvd, mech:cognition, broad; descriptive by row 29, modifiable (smoking) or preventable (bp) put to the lead. FinnGen's smallest flagging factor at the tag about 1.40. Lessons: read the r² ≥ 0.5 window before calling a set 'unphased'; Rosoff's ST09 lists the earlier GWAS hits with their counted alleles, ready to phase. Lessons: a fetch script made by sed from the last one must keep its variable line (a `/ensembl/d` deletion took `R=` and `V=` with it; the empty rsID made `^()\t` match every line, stopped before LifeGen was read; the junk cache files deleted); stop a background fetch with TaskStop, not pkill (auto mode refuses pkill as interfering with workloads, rightly). FinnGen R11 may lack a common lead (T 0.097 in Finns): look up by position before calling it absent, then read the best tag. Wright S9 prints the other allele again (G for A), settled by the UK Biobank arm's sign against Timmers at the same SNP.
- **68 USP2-AS1** (2026-11-12), tier B kept, a rare-variant single discovery: Pilling 2017's both-parents-top-10 % analysis (rs139137459, A 0.4 %, P 2.7e-8), not significant in the continuous analyses, with the authors' own caveat on rare variants carried. No independent replication (FinnGen flat the same side; Timmers' LifeGen look-up only at rs151091095, one-sided 0.104), no powered contradiction, red flag unscorable (binary parental case scale, D28.1, D26.3); UK Biobank's own looks split (Zenin healthspan for A, Park's own survival against at one-sided 0.027); lifespan + from Pilling's own attained-age deposit (A longer, one-sided 0.0027), put to the lead with 0 the option. No Open Targets record: C4/E4, no gene. Row 67 was already the pilot's, so 68 followed 66; D29.9-10 confirmed 66's defaults, to be cited at 66's next touch. Lessons: Timmers' Figure 2 caption says r² > 0.95 proxies, but its USP2-AS1 tag cannot be (frequencies 0.0081 against 0.0039 cap r² near 0.47): check a sheet's proxy before reading it as the lead; Pilling's Table 2 β is the bold analysis's, and for a binary top-10 % analysis its sign reads as at MC2R (q37); a `--rows` filter with `\t` misses Zenin's deposit (the raw file is not tab-separated), so Zenin's line came from an earlier `\b` batch: the absence of a LifeGen or Deelen line was checked with filters known to find other leads.
- **66 TYR** (2026-11-12), tier B kept, rows 35 and 63's shape: Zenin's healthspan hit (P 2.35e-13) with the parents' death (one-sided 0.010) and Park's own survival (0.0024) as D16's co-occurring lifespan studies, all UK Biobank; FinnGen flat and Deelen leaning against, the flag unknown under D28.1. Two defaults put to the lead: a trade-off (G raises vitiligo, P 1e-43, and MTAG glaucoma) makes the row descriptive by D18.2 against D25.11's skin_sun modifiable; and E1 TYR on the coding clause though the set's only QTL colocalisation is NOX4's (one artery tuQTL), which D24 would count as a rival for a non-coding lead. Lessons: Deelen's position-keyed lines stay in prose (ungrained as studies), as at 65; Zenin's replication at power 0.89 (one-sided 0.038, heterogeneity P 0.039, D29.6) is a smaller effect replicating, not `replication_failed` (D25.13; first written as a cap, advisor); state the smallest flagging factor (FinnGen 0.61, Deelen 1.40 on Zenin's β) when the flag is unknown; genotype text follows the actionability default (sun advice dropped with `descriptive`); Park's deposit swapped again (the file's A at 0.695). The `check quotes` full run takes over two minutes: run it in the background.
- **65 HSD17B12** (2026-11-12), tier C (seed B), rows 10 and 54's shape: Wright 2019's current-age GWAS (raw 3.6e-9, genomic control 4.8e-7), the Catalog's only line; every independent look-up nominal in A's direction (FinnGen 0.039, Park 0.012, Zenin 0.013, Timmers and Deelen one-sided under 0.05). Lessons: the row check refuses a phenotype over six words; Deelen's and Park's lines key by position, so they stay in prose (ungrained otherwise), as FinnGen's; Park's deposit is swapped here too (the file's A at 0.536 where A is 0.46); Open Targets' per-set beta belongs to each set's lead: ask `variant{id}` per set (here the lead leads none of the blood-pressure or sleep sets, q801). Absence from Wright's S8 or S9 is a cut (P 3e-3, clumped representatives), not a null. Independent looks counted by sample family: UK Biobank (Timmers, Park, Zenin), FinnGen, Deelen (99th inside 90th), so three, not six. Consistent nominal support in three families still leaves C under R-TIER-4; put to the lead with default C. Corrected after the advisor's read: the uncited HSD17B12 function clause dropped, RDW and linoleic acid tokened at the same 0.9 cut. D29.7 (the lead): C stands.
- **Batch-7 corrections** (2026-11-12, the lead's handoff, D29.3-6), one commit per row: 60 634d0ea, 63 5a52f70, 64 bd1dc25, 61 d67ea9c, 13 46d7696, 62 83e9526; then the lead's two add-ons: Zenin p_value strings aligned with p_value_num in 22 studies (b5432ba; its message says 21, it is 22) and 93's Wright proxy allele T on the forward strand (74a024f). Lessons: a corpus heading's depth is `full_text`, not `full text` (the check calls the note missing otherwise); a derived one-sided P needs p_value the two-sided (D26.13's rule check); `&` inside a run_in_background command dies with the parent, so chain fetches with `;`; Beekman 2010's PNAS supplement is unreachable (PNAS 403, PMC 404, Europe PMC no zip), a fetch-supp gap to file; Ensembl's pairwise LD in TSI reaches what CEU's window omits. Row 35 still owes its Zenin-effect recompute at its next touch.
- **64 BET1L** (2026-11-12), tier B kept, the seed's allele reversed (T longer-lived): BBJ's survival hit (P 5.9e-9), replicated only at a proxy in Europeans (LifeGen P 0.0051). Lessons: a table footnote naming the HR's allele can be wrong; test it against the paper's own APOE lines with printed alleles (here the main text's APOE HRs are the reciprocals of Supplementary Data 2's, so per reference allele), and against the proxy's direction in the text (advisor). The Catalog's '?' allele and Open Targets' PICS beta are one source, not two. Ensembl's pairwise LD is empty for a variant with no 1000 Genomes genotypes: unknown, so bound the r² by frequency (0.5 here) and say both readings. `fetch-supp --rows` is matched against the raw line, so a tab pattern finds nothing in Zenin's comma-separated .csv.gz: three empty windows read first as 'no line below 1.24 Mb' until an rsID fetch found the proxies (advisor); a positive control must use the same pattern as the test. Tooling item to file: say the match is on the raw line, or match the rendered one. Supplementary Figure 3 (an image) read through a throwaway PyMuPDF render settled the direction directly. An APOE factor taken from a sample whose ε4 is weak (BBJ, HR 1.05) inflates every expectation, and no second calibration exists for own survival, so the flag is unknown. D24 counted at H4 ≥ 0.8 over the one set: SIRT3 14, BET1L 7 of 25, so E3. PheWeb.jp has the proxy's PheWAS with its allele, but no corpus note: the Catalog's two lines carried the allele instead. D29.2 (the lead, 639772018): the reversal stands; the row already cites the footnote (q10) and the three readings (q17, q28, q29; q14, q15; q30).
- **63 TCF7L2** (2026-11-12), tier B kept: Zenin's healthspan hit (P 4.2e-30) with Zenin's parents' death as D16's study (one-sided 0.048) and FinnGen death passing outside UK Biobank (one-sided 0.017); B, the curator's default, settled by the lead as D29.1 (A would have needed the flag calibrated from the co-occurring lifespan study's effect, as row 35 did, and a FinnGen database line counted as a replication). Lessons: no source prints a healthspan-to-lifespan calibration, and a ratio of APOE's lines from Zenin's scale is the curator's own conversion (D28.1; ε4 barely moves healthspan, β 0.0137, two SE from zero); row 35 instead calibrated from LifeGen's beta1, which D25.11 accepted, and the two readings part at every healthspan-anchored row: asked of the lead. A query that returns zero needs a positive control (the same QTL query on 35's set returns 114). Pilling 2016's rs7903146 line is a diabetes score's weight, not a test. A curator-run FinnGen database line cannot be a study entry (`check rows` refuses db- notes), so it is named in prose and cited from the axes; whether it may count as D22.2's replication is asked of the lead. Zenin's Table 2 and component lines name rs34872471, so they enter as `proxy_rsid` on the lead. mvAge ST06's Q P (9.3e-13) is the read for 'acts through its own pathway'. Open Targets' variant query lists only the first 100 of 845 sets: query the study's own sets by id.
- **62 LINC00865** (2026-11-12), re-tiered D from C (D25.1): Beccacece 2026's Calabrian GWAS (705 people) hit, G +1.73 log OR, P 2.9e-8, reversed in the paper's own SICS replication (−0.91, P 0.10; power 0.93, heterogeneity P 3e-5 on one scale), replication_failed; no independent p < 0.05 G's way. Read from the abstract and the journal's supplement only: the journal text is closed, the CC BY bioRxiv preprint answers 403 to fetch-supp (curl gets 200, so a user-agent gap: tooling item, unattended), Europe PMC holds it (PPR1230815) without text. SICS's size, design and overlap are unread; locus 109 (rs113181552, the same paper) needs the same text, and its SICS line is −0.27, P 0.56. After the advisor's read: "none among those read" (the abstract's external datasets are plural), SICS's ancestry only from its acronym, 3.3 % is the case-enriched sample's frequency, "leaned the other way" for a P of 0.10. Lessons: a winner's-cursed effect from a 705-person sample makes almost any replication 'powered' under D21; say how fragile the flag is (80 % power at 80 % of the effect). A deposit's swapped columns showed again at Park's GRCh37 10:91,967,164.
- **61 CELF2** (2026-11-12), tier B kept, row 13's shape (D19.2): Park's women-only rare hit (T +0.0369, P 3.1e-8), the men the other sign (4.2 SE apart), FinnGen null and unpowered, LifeGen and Deelen silent. Lessons: before reading a single-study hit as B after D28.13, read the discussion's own sentence on it, whole (here no hedge). Show a deposit's column swap on each file's own lines (the men's APOE line), not by inheritance. A D21 expectation is like for like: the both-sex estimate against a both-sex look-up, the stratum's as the generous bound; when no calibration flags, D25.3's mean is not needed. State a fetched window as the --rows pattern kept it. A Finnish null at a variant ten times rarer there is rarity, not a small sample. Owed (unattended): row 13 says the women's PRKD3 estimate is not known; GCST90551886 now answers it, to be read and written in. Done 2026-11-12: women A +0.0025, P 0.82, men +0.088, 4.4 SE apart (pmid-40021682#q59 to q61); "not known for women" became "no such link seen in women". The whole cohort's deposit line also made row 13's FinnGen null computable (the advisor's catch): like for like it flags under APOE's (power 0.93, P 0.002) and MUC5B's factor (0.83, 0.006), the mean unknown (D25.12), so no token (D26.3); put to the lead. Lesson: a new deposit line on a row's discovery reopens every D21 sentence that said power was not stated.
- **60 LINC02907** (2026-11-12), tier B kept, row 47's shape: Pilling's second top-1 % hit (A +0.0133, P 4.0e-8), the authors' own "may be anomalous", no independent replication (Deelen lacks lead and proxy), FinnGen against, red flags unknown (D26.3). D or C asked of the lead, B meanwhile; the lead ruled D (D28.13): a hit its own authors call anomalous is an overfit source, as 41, 44, 48, while 47's authors only called theirs suggestive and Deelen replicates it. Lesson: the authors' own doubt of a call decides before §4.1's letter; a single-study genome-wide hit they call anomalous is D, not B. Lessons: Timmers' direction string puts UK Biobank first, so a "+-" meta lean with a UK Biobank discovery is the discovery's own people, and the independent arm leans against; read it, never file it as "leans the same way". The methods can give two frequency filters (here 0.1 % for the scan, 1 % for the imputed set): read both whole before claiming none was stricter. An authors' "no peak" rests on their LocusZoom plot, not on the top-1000 table, so a table-based argument answers only the table. Cite the line that carries a number (VEP's distance sits on the transcript line, not the summary line). Genotype text follows the tier's ladder word (B: likely) even when the authors doubt the hit.
- **59 ABO** (2026-11-12), tier B kept on the lead's D28.7 (C in the first two commits): Timmers' Bayesian-scan locus without row 51's Foote anchor. Lessons: D27.3's list (ABO, IGF2R, POM121C, GBX2/ASB18, HP) assumed Foote reaches each locus; check before carrying B: Foote's deposits are Q-filtered and can lack a whole window (four factors here), so fetch all seven factors and list Foote's Open Targets sets (`credibleSets-foote7-all.json`, 426, all on one page) before reading an absence as untested. Factor 3's file sha256 equals row 51's, the check that an empty `--rows` result is the deposit's, not the fetch's. A `pgrep -f PATTERN` wait loop matches its own command line and never ends; wait on the fetch logs instead. Zenin's q3 'ABO' is Fortney's rs514659 (r² 0.42), so read the paper's look-up SNP before citing a sentence for a lead. The age moderator passing the paper's Q is DIRECT even when the band test falls short (as 57). After the advisor's read: grep the proxies' catalog lines for disease by allele, not only for ageing words (the trade-off sat at rs115478735 and rs635634, not at the lead), and phase each proxy (LifeGen's sign, or frequency with D′ 1); count every row of an Open Targets listing before a "none within" claim, and never pass it through `head`; an empty `--rows` result is checked complete only where the file's sha256 is known. The lead's D28.7: B, on the paper's own Bayesian call (D17.3), never A; my C rejected (the Bayes-factor P is the paper's genome-wide call, not a study P to set aside). `check rows` reads R-TIER-4 from a study cell, so the call goes in as its own study entry (P 1.9e-8, significant) beside the CES entry kept suggestive. Foote is checked at IGF2R, POM121C, GBX2/ASB18 and HP as each is reached.
- **58 ALDH1B1** (2026-11-12), tier B kept, row 31's shape with replication_failed. Lessons: compare a case-control discovery's control frequency with every reference file before tiering; here the cases sit at the population value and the controls at half, on the whole haplotype, which is the R-TIER-2 confounding, asked of the lead (D or B). A rounded printed P (LGP 0.3) gives p_one_sided as half of it (D26.13), not the Z's tail. A CEU r² 1.0 tag whose frequency differs twofold in the paper's own cohort is not the lead there. Under a single conversion (Deelen, or FinnGen, from NECS through Timmers) the mean factor cancels, so only LifeGen gets two calibrations; my first script missed it at FinnGen: say "one conversion", not "both calibrations". The Open Targets variant query needs the colocalisation query on each set (`coloc-<studyLocusId>.json`); the summary's recipe lacks it.
- **56 TOX** (2026-11-12), tier B kept (seed B) on row 37's default. A fathers-only Pilling discovery whose tier
  turns on the calibration basis: from the fathers' Figure 2 effect (0.0824) Deelen's 90th flags under both factors
  and the row would be D; from a both-parents effect (0.029 to 0.042: Timmers' pooled 0.0358 and Pilling's P at a UK Biobank-only SE; not the
  fathers' SE, too large for the bigger sample) under APOE's only.
  Put to the lead with 37's question, and whether Wright's AncestryDNA fathers at rs7815098 (r² 0.39, one-sided about
  0.040 after genomic control; S9's label is the other allele, so the β counts the minor T, which travels with the
  lead's G) would block a D. Read a tag's pairing from the frequencies and the UK Biobank arm before asking anyone;
  an Open Targets null by key gets the rsID search too, and the best tags'. Lessons: `fetch-supp` names a REST answer after the
  URL's last segment, so two Ensembl calls on one rsID (variation, VEP) overwrite each other and an LD call lands as
  `1000GENOMES_phase_3_CEU`: always pass `--name` (to file at idle). A FinnGen line is not a study entry (`check rows`:
  a database release is cited from an axis or a flag); it lives in the tier's prose and cites.
- **55 RP1** (2026-11-12), tier D re-tiered (seed C), row 45's shape (D26.8). An indel lead: LifeGen and Zenin have no
  line for it (read at rs13279568, r² 1.0, phased by Deelen's own file, where the proxy's 0.39 allele has the
  insertion's sign and frequency); FinnGen writes it G/GCT at GRCh38 54,566,349, Open Targets has no record under that
  key or the proxy's (8_54566168_G_A; a guessed position 54,566,169 answered null too, so read the position off
  Ensembl first). Deelen's Table 3 parental longevity line is on the discovery's own scale (no calibration, D25.3),
  checked at the full and the half effect as row 26. Exceptional survival filed 0 as row 26 (a contradicted
  discovery), not `−` for the parental line's nominal opposite. Settled: `−` (D28.3; D28.10, the discovery gives no `+` on a D row).
- **54 PURG** (2026-11-12), tier C re-tiered (seed B), row 10's shape: rs11783562 is Wright's S8 `Male_Female.AGE` only
  (raw 8.1e-9, genomic control 8.7e-7), not in S9; FinnGen R11 death (alt G β −0.0244, P 0.0010) is the independent
  nominal support. Lessons: grep Wright's S8/S9 by position, not only the rsID (three S9 neighbours turned up); the
  FinnGen file fetch needs `--name finngen_R11_DEATH.tsv.gz` (the suffix-less `.gz` is refused, still to file); a
  Wright age-study PICS set counts for causal confidence (§4.5 lists VIABILITY_AF as scoring, D17.2), so C3 and E2 WRN
  by the letter, put to the lead with C4/E4 as the alternative (the set is built at the raw P). Deelen power from an
  age-scale discovery β is not computable; Timmers' β under APOE's factor is said beside it. Settled: C4/E4 (D28.5).
- **52 LPL** (2026-11-11), tier B kept (seed B), row 50's shape (mvAge with Timmers co-occurring) on a missense lead, with the seed's second rsID a separate, stronger-classed signal (row 37's shape for it: named, queued for the scout, D25.6). Lessons: when two seed rsIDs differ greatly in frequency, the frequencies alone bound r² (here below 0.05), which settles independence where Ensembl's CEU panel holds one copy of the rare allele and the pairwise endpoint answers nothing; one study fine-mapping each SNP into its own set (Aragam's coronary disease) is a quotable second proof. Keep the second signal's evidence (Wright's P, its sets, Wright's CVD sentence) out of the lead's cites. The GWAS Catalog's association pages are numbered from 0 (`page=0` first); every earlier fetch began unpaged, which is page 0, so none was missed (checked for rs11556924). Calibrate Deelen before calling it weak (D25.3): at rs268 it looked too weak by SE alone, but APOE's factor makes it powered (0.99) and a flag (heterogeneity P 0.006), the mean factor not; a protein-change name comes from a fetched record (VEP gives Asn318Ser), never from memory (the legacy 291 numbering went). Triglycerides have no §4.2 `act_test`; asked the lead, default descriptive.
- **51 ZC3HC1** (2026-11-11), tier B kept (seed B) on a default sent to the lead: the first of Timmers 2019's Bayesian-scan loci (ABO, IGF2R, POM121C, GBX2/ASB18, HP to come), conventional P suggestive (2.1e-7), so the tier turns on Foote 2025's frailty factor 3 (8.9e-17 at the lead). Question to the lead: A (D23 and D26.6 make Foote healthspan-class, and Deelen 2019 replicates independently), B (the default: a Genomic SEM factor, called multivariate in its own deposit, read as D18.3 reads mvAge) or C (a factor cannot anchor; R-TIER-4 on Timmers alone; C4/E4 would follow by D25.5). Lessons: Foote's deposit (GCST90624049, GWAS-SSF, GRCh37) gives the allele the Catalog record leaves as "?"; fetch-supp reads an uncompressed .tsv with --rows. Open Targets sets of two SNPs colocalise at H4 about 0.995 with any other such set, so a GWAS colocalisation there shows one haplotype, not which trait. Check a trade-off study's ancestry at its Catalog study record (`study-GCST…`) before carrying it by a proxy whose LD differs by ancestry. Read every page of a Catalog listing before calling a trade-off (the disc herniation line was on page 0 of three, rs11556924 has 141). FinnGen under APOE's factor can pass the power bar (0.85) and still raise no flag on heterogeneity (P 0.084): state both.
- **50 FOXP2** (2026-11-11), tier B kept (seed B), row 29's shape (mvAge plus aging-GIP1 and its FinnGen and Biobank Japan look-up), with that look-up and FinnGen leaning against. Lessons: a database release (FinnGen) cannot be a `studies` entry; it lives in the prose and the cites. Timmers 2022's Supplementary Table 6 has no APOE line, so its APOE factor is unknown; the mean over the other 22 look-ups (inverse-variance, 1.6 years per aging-GIP1 unit) and over the eight that hold up (7.0) both leave the FOXP2 look-up underpowered. An inflated SE in that table flags a SNP nearly absent in Japan (G 0.02 EAS). Open Targets credible-set betas are the set lead's, not the queried variant's: read a sign only where the row's lead tops the set. A heterogeneity P includes the discovery's SE too (as row 40's), not the replication's alone; the first commit (c3150b4) left it out (1.8e-4 for 9e-4). Put to the lead: whether a nominal opposite result with heterogeneity P about 9e-4 but power 0.50 should weigh on lifespan `+`, beside D26.6's 0 on a genome-wide opposite (default: `+` kept, the lean named).
- **49 BMPER** (2026-11-11), tier D from B (D22.3 with D21's red flag; D25.1 only if dataset 2 may count; default sent to the lead with the question whether an arm inside a pooled P can contradict it). Lessons: read Table 1's per-dataset columns, not only the meta: a pooled genome-wide P can be one dataset's while the other runs the other way. Liu's chip-plus-GWAS design means dataset 1 and the survival analysis share people and genotypes. On Liu's scale, take the APOE factor from Liu's own TOMM40 rs2075650 line against Timmers' rs2075650 (3.56). The loci's mean factor divides when carrying a longevity log OR to the parental scale and multiplies the other way; 48 and 33 had it backwards (fixed, ea1766f and the 49 correction; read off Figure 4's sheet: Alpha is the calibrated longevity β over the lifespan β). Ensembl fetches of one rsID on both builds need `--name`, or the second overwrites the first. Zenin's deposit matches by rsID, not chr,pos (the positional regex returned only the header). `check quotes` takes no -v. Settled: D on D22.3 (D28.8); exceptional survival `−` on Deelen's 99th (D28.10). C2/E1 BMPER stand (D22.3, not an overfit source, so D28.12 does not reach them).
- **48 IL6** (2026-11-11), tier D from B on D26.14 (asked with default D; the lead ruled D on 41's overfit ground, not D25.1). Lessons: a discovery's own group later disowning the SNP (Liu 2021's QC line) plus a control frequency far below the reference is the overfit-source pattern; check the same group's later papers for the lead. Zeng's supplementary PDF (Supplementary Table 3) holds the authors' own European look-ups. Timmers' Figure 2 sheet can print the other allele's frequency beside the named allele: take the allele from the deposit. Deelen's deposit lines carry no rsID (ungrained); quote Supplementary Data 1's line, which names it. Open Targets' credible-set `locus.rows` lists top members, not the queried variant: check `variant id` before reading a PIP. A `cat >> file` with no heredoc in a script waits on stdin: never write one. Settled: healthspan `−` (D28.3); C4/E4, gene empty, IL6 in prose (D28.12; C1/E3 rejected).
- **45 PRELID1P1** (2026-11-11), tier C kept (D since D26.8, no trade-off) (the seed's C; column 3 is `tracks`, column 10 `seed_tier`: read the right one). Lessons: when the GRCh38 reference is the minor allele, Open Targets keys the variant ref_alt by the reference (6_126665850_A_G; G>A returns null) and FinnGen's beta is per the major alt, so negate it. A suggestive discovery can still raise D21's red flag against LifeGen, carried Deelen to Timmers' scale (divide by 4.84, or by 4.84 x 0.4175): flagged under both, so replication_failed, tier C kept since D25.1 is for genome-wide discoveries (D put to the lead). FinnGen is not a study entry (a database release; prose and cites only). Phenotype is at most six words. Settled: exceptional survival 0, not `+` (D28.10: the discovery gives no `+` on a D row).
- **44 unnamed (PLN region)** (2026-11-11), tier C (D since D26.7, overfit source; lifespan untested), the first seed entered by a credible set alone (tracks G, no tier vote). Lessons: before treating a deposit's P as a study's finding, check the paper's own variant filter and its list of genome-wide loci; the deposit holds variants the paper excluded (Park tests MAF ≥ 0.1 %, its deposit goes far lower). Read the frequency (after any column swap) before anything else: 0.999965 is a few dozen copies. Check the minor allele's ancestry in gnomAD for the lead and two or three co-significant neighbours (one African haplotype here). A locus_name the seed leaves empty means `<id>.yaml` and `locus_name: ""` (check rows says misnamed otherwise). A note's reading heading is `## Reading DATE, <depth>` only (record, supplement, full_text); anything after the depth breaks the whole note for every row. `check rows` counts `unharmonised` (effect_allele not the longer-life allele, §6.2) in its summary but prints no line for it under -v: to file with the tooling seat. An absence in a look-up file is shown by quoting the lines on either side of the position and, for an rsID-filtered fetch, including neighbours as positive controls. When rows are placed across builds, check the offset on a variant quoted in both. Which seed loci share a shape is read per locus (all its rsIDs), never from rsID lines: only 44 and 75 are G-only; 75 (KLF12) is from the same deposit. Settled: C4/E4, gene empty, PLN in prose (D28.12, superseding D26.7's E2 PLN); 75 is read the same way.
- **43 FOXO3** (2026-11-11), tier B kept (healthspan 0, mixed, since D26.6; Broer a candidate meta-analysis), row 27's shape (Timmers 2020's multivariate locus with Timmers 2019 co-occurring). Lessons: a famous candidate locus can still lack a genome-wide GWAS result; Broer's 1.85e-10 is a look-up pooled with the published candidate samples (Deelen's table prints 10,574 cases against the GWAS's 6,036), and Timmers 2020 says FOXO3 was never genome-wide; put to the lead (A alternative). Read all of a variant's Open Targets sets (214 here; the first 100 missed the frailty set). Phase two SNPs from frequencies and r²: opposite coupling caps r² at p1·p2/((1−p1)(1−p2)) for the minor alleles. A Timmers 2020 harm line (macular degeneration) is a quoted trade-off at the locus; the row needs `negatives` when it carries `tradeoff`. The multivariate signal colocalises with lower FOXO3 in blood, so conclusions never say G raises FOXO3. After the advisor's read: grep the GWAS Catalog at a set's lead too, not only at the row's SNP (rs6911407 at r² 0.98 carried Wright's AncestryDNA replication and the cognition direction); a variant block takes its effect and significance from one study, or says it is split; a harm quoted at a weaker tag is worded as a nearby marker's; an abstract's run-together headings ("ConclusionsWe") and a reference number glued to a word ("consortium7") break the quote check's word boundary. Owed to the lead: the A question (Broer's pooled P with AncestryDNA) and the healthspan cell under Foote's cognition factor.
- **D25.13 sweep** (2026-11-11; the lead, 639502812 and 639505086), one commit. Found by scanning every row's study entries and verdicts for a same-side P of 0.05 to 0.10 (the scratch scan's two regexes), not from recall: it added 10, 11, 12, 27, 29, 33, 67 and 71 to the six the lead named; the lead was told before they were folded in (639506970). Tier moves 2, 17, 18 C to B; 18's rests on Liu's printed P (D17.3) and a weak European replication beside Deelen's powered null, put to the lead as the raise to attack. 27's and 71's AncestryDNA fathers (0.0496, 0.0498) pass by a hair; 93's mothers now quoted from S9 (q79, q80). Lessons: halve only a printed two-sided P, on the discovery's side, at the lead or the tag already read; a value already one-sided (Timmers 2022's FinnGen/BBJ, Timmers 2019's longevity look-up) stays; keep the printed P as not_significant and give the one-sided value in the test text; a raise moves `verdict`, the outcome cells and the genotype texts' certainty words too. After the advisor's read: the first scan's regex missed second values ("P 0.21 and 0.061") and statistical_test strings, so scan the whole text for a bare 0.0[5-9] and read each hit (it added 36's healthspan cell); Wright's Table 9 AncestryDNA P is raw (its legend), while the paper calls on genomic-control P (S Table 3's λ: mothers 1.113, fathers 1.182, quoted q82 to q84), so a raw one-sided pass near 0.05 can vanish after correction (27, 71, 39's fathers); `check rows` exiting 0 on 18 at B does not mean R-TIER-2 was met: Liu's entry is `meta_analysis`, so the rule never fires on it.
- **39 ILRUN** (2026-11-11), tier B kept (D18.3), with an independent nominal replication in AncestryDNA's mothers at a tag. A trade-off by D18.1's letter (the longer-life A raises LDL and apolipoprotein B) put to the lead as the row's judgement call: the same haplotype has less heart failure and thrombosis, so the harm is a risk factor against diseases running the other way. Lessons: a database release (FinnGen) cannot be a study entry, cite it from an axis; a tradeoff locus needs `negatives` on the variant; Open Targets' plain `colocalisation` returns GWAS partners only, so query `studyTypes:[eqtl,...]` for QTLs; the GWAS Catalog's GCST90501xxx NMR lines print the opposite sign to Open Targets' sets for the same accessions, so they are not read for direction; Wright's S9 counted allele is anchored by the UK Biobank arm's sign against Timmers (row 15's method), FinnGen's tag agreeing. After the advisor's read, D25.13 as amended (it holds back to every row) applied at once: Deelen's 0.070 and 0.055 are one-sided 0.035 and 0.027, so exceptional survival is +; row 14's 0.060 joins the retro sweep. The proxy block was checked past the ±250 kb window from its edge SNP (rs112563428): it ends inside.
- **37 HCP5** (2026-11-11), tier B kept; after D25.13 (the lead, 2026-11-11) without replication_failed: a replication's P is read one-sided in the discovery's direction, and replication_failed marks a sample that fails, not one that replicates at a smaller effect even with a red-flag heterogeneity. Lessons: the pairwise LD endpoint answers pairs megabases apart (db-ensembl-116#q242, 2.7 Mb), so an empty pair with both SNPs in the panel reads as r² below 0.05 whatever the distance; the window listing reaches only 250 kb either side. A Wright S9 tag closer than Table 3's lead can change the numbers (rs3130467 r² 0.95 against rs1265159 0.83): grep S9 for every r² ≥ 0.8 proxy, not only the named lead. Wright's printed heterogeneity P (METAL) differs from one computed from the two arms' betas (0.040 against 0.11): state both. Check a Catalog trait's study ancestry before carrying it by a CEU r² (the six psoriasis lines were Egyptian, Taiwanese, Chinese or unreported). Cache every proxy record a row's prose counts (`fetch-supp` per rsID), never curl output. Timmers 2019's Figure 5 source data (age and sex bands, moderators; `elife-39856-fig5-data1/2-v2.xlsx`, now cached) print an allele suffix that is neither consistently the lengthening allele nor the other one: read the moderator P values and band contrasts, never the suffix's direction. The owed sweep of Figure 5's loci against the curated rows is done (see its PROGRESS line; the lead: "schedule it as you did Timmers 2022's"). Lessons from it: read a band's shape within a locus only (Beta and Z disagree in sign at some loci), never a class from the fathers' 90-120 band, never sex_specific on a nominal moderator that fails the paper's FDR; a null moderator alone is not constancy. Unrowed Figure 5 loci: ABO, 13q21.31, IGF2R, POM121C, HP, GBX2/ASB18, ZC3HC1, FOXO3A rs3800231 (for 43), APOE (for 96). rs3131621 queued for the scout (D25.6).
- **33, 35, 36 and the corrections to 31, 17** (2026-11-11). 31 ended B (D25.10, Deelen's nominal look-up lifts
  R-TIER-2). 33 5q33.3 B kept, A put to the lead (Timmers' parents as a smaller-effect replication). 35 IRF4 written
  A on D16, ruled B (D25.11: healthspan replicating healthspan in UK Biobank counts nothing toward A; a scoring-class
  replication outside UK Biobank is needed); every skin_sun row is modifiable, act_screen:skin, so 17 moved too.
  36 COX11P1 B, replication_failed: Park's own FinnGen look-up fails with power 0.97 under an APOE factor scaled
  within FinnGen; D25.12: MUC5B alone is not D25.3's mean, and a colocalisation alone is E2 (D24's rival check said
  unrun). Lessons: Park 2025's deposit (GCST90551884) swaps its allele columns, every β and frequency belonging to
  `other_allele` (APOE's ε4 at 0.84), so directions come from the paper; Zenin's deposit gives raw P (divide Z by
  √1.053); a triallelic lead gets no LD pair from Ensembl, so use a tag; FinnGen r11's PheWeb API shows null for a
  non-significant endpoint, so read the full file (`--name x.tsv.gz`, a suffix-less `.gz` is refused). To file with
  the tooling seat at idle: fetch-supp cannot render PMC HTML or XML; the suffix-less `.gz` refusal; the grch37
  release check reads the main server; fetch-supp cannot store an empty answer (an Ensembl LD `[]` is "no_text",
  so a below-floor null cannot be cited).
- **32 intergenic 5q14** (2026-11-11), tier C (seed B), row 16's sister from Chang 2022, D16 as there. The allele is not East Asian only: gnomAD Finns 0.023 and admixed Americans 0.028 carry it as often, non-Finnish Europeans 0.0008, so the European look-ups hold no line for it; the FIN-window SNPs at r² 0.74 run at 1 % in LifeGen and Zenin and do not tag it there. The replication arm is separate people of the same cohort and team, already inside the meta P: not a replication on its own (row 18's dataset-inside-the-meta precedent; D19.1 is about overlap, not this), settled by the lead as D25.9 (an arm inside the pooled P replicates nothing); row 16 reworded to match. Advisor: grepping row-filtered cache files is no search; run literature_search on the rsID and record it. Open Targets' one-variant PICS set: C1 by construction (row 19's wording); L2G XRCC4 0.85 with no colocalisation, E2 under D24, the first E2 on a one-variant set. Note depth for database records is `record`, not `database` (check quotes refuses it). A quote ending against a reference numeral ("frequency14") is not found: end it a word earlier.
- **31 LINC02064** (2026-11-11), tier C (seed B), B and D put to the lead. 30 TERT skipped: the requirements' `ageing_markers` names rs2736100 itself, so it waits on D4 with 23 (now in PROGRESS's D4 line). Row 19's paper (Gurinovich 2021), a common SNP this time. Deelen's 99th percentile is a scoring-class replication leaning the discovery's way (rs694966 P 0.0119), but independence is unknown: Deelen's cohort list (pmid-31413261#q80) has no NECS, yet holds LLFS and the Longevity Gene Project, and NECS's controls are in the unread main text (fetch_fulltext on PMC8190315 retrieved nothing). LifeGen and Zenin read at the well-imputed proxies, not only at the lead (advisor): the lead imputes at info 0.82 with A 0.39, its proxies at 0.995 with 0.31. Power by Timmers' own APOE conversion (pmid-30642433#q91), with NECS's rs429358 row against LifeGen's (factor about 9.4, crude odds ratios, derived). Zenin's `--rows` regex is `\b(...)\b`, not `^(...)\t` (its file is a CSV; a tab regex matches nothing). Gurinovich's Supplement Table 1 lists every SNP past 5e-8, so proxies missing there are informative (advisor's second pass): an r² 1.0 proxy carries the lead's Z, so a lead alone just past the cut rests on its own imputed calls. D22.3's exception is proxies leaning in the flat look-up itself (row 18's LifeGen), not a lean in another study: C here is by analogy, D the alternative. Lesson: read a look-up at the lead's well-imputed proxies as well as at the lead before resting a red flag on it.
- **29 MAML3** (2026-11-11), tier B kept, with a counted independent replication (FinnGen and Biobank Japan, via Timmers 2022's aging-GIP1 lead at r² 0.96), held at B by D18.3 because both genome-wide results are multivariate; row 25 was A on the same look-up only through Timmers 2019's genome-wide hit. Open Targets' `credibleSets` beta is the set lead's, not the queried variant's: read no direction from it without phasing the lead. Page all sets (`page:{index:0,size:100}`) before a trade-off or mechanism call; the first query returns 25. Mechanism smoking_lungs by row 14's rule (the lead leads three smoking sets), general_ageing the alternative put to the lead. Wright S9's printed allele checked on this locus at rs6840907 (S8 prints the counted allele, LifeGen agrees). Timmers 2022's MOESM6 prints NA for MAML3 (no fine-mapping). The owed sweep of Timmers 2022's survival look-up (MOESM1 Supplementary Table 6, all 23 leads) is done (see the sweep line in PROGRESS): 21 and 4 have new study rows, 28, 7, 15 and 67 prose. Its "Freq1 (BBJ)" column does not match 1000 Genomes JPT (TRAIP 0.50 against 0.76, NEGR1 0.20 against 0.029) and tracks Supplementary Table 4's discovery frequency within 0.02, yet prints 0.00 where Japan does not vary; what it holds is unknown: quote it as printed, never as Japan's frequency. Japan's share of a look-up's information is estimated from the two FinnGen-only rows (N 218,396, 15,152 deaths) by deaths × 2pq (advisor's second pass: NEGR1 about 30 %, not "Finnish only"); check East Asian frequencies in 1000 Genomes before writing ancestry [EUR, EAS]. Lesson: when a paper is first used for one row, sweep its whole look-up table against the curated rows then, not later.
- **28 RNU1-63P** (2026-11-11), tier B kept (PROTECT:ABSENCE_OF_RISK dropped, D26.5), on the seed's lead rs28637671 alone. mvAge only (1.95e-8, T healthier), D16 by LifeGen (T, P 5.8e-4); the lead is not rs13141210's shadow (r² 0.095 bounds z at about 1.4 against 3.44). Open Targets has no record of the variant under either allele order (`variant null` for T_G and G_T): C4/E4. Wright's only candidate tag is rs1481245 (r² 0.51, a weak proxy as row 10's 0.53), AncestryDNA fathers raw P 0.016, A with the lead's T. Ensembl's LD endpoints have a 0.05 r² floor that a lower `r2=` does not lift (window listing's least value 0.050020); a pair the endpoint returns empty, both SNPs in the panel, reads as r² < 0.05, cited from the window listing. The seed's rs13141210 is a separate signal with a stronger case (lifespan 9e-6, AncestryDNA at r² 0.94 tags, its own mvAge set in Open Targets): kept out of this row's axes as row 25 kept ADD1, and its own row put to the lead. Advisor's second pass: "no other trait" checked at the lead's 54 proxies (r² ≥ 0.8; the catalog one by one, Open Targets' search on the top ones): one sub-threshold record only; rs1481245's paracetamol sets are rs13109040's (r² 0.39); the proxy bounded both ways (lead predicts z 2.5; rs13141210's tags could give 1.6 of 2.4); rs13141210's tags' direction left unread (phase undetermined at 50/50). Lesson: when the lead has no record, run the trait search over its proxies before writing "no other trait".
- **27 LINC02513** (2026-11-11), tier B kept. Row 20's shape (Timmers 2020 MANOVA plus mvAge, D16 by LifeGen P 0.0016). Rosoff's Supplementary Table 6 prints the alleles A G with G's beta; Table 7 (effect allele first) and the catalog's rs17499404-G anchor the direction. Open Targets has no mvAge or Timmers 2020 set on 4p14 although the catalog names the SNP top hit of both (study-sets probes, q413-q414): C4/E4 stands by the longevity-set rule; KLF3 (L2G about 0.75 on the blood-pressure-coloc frailty and lymphocyte sets) in prose only. Foote 2025 frailty (PMID 40759756, title-checked) is genome-wide at rs2291433 (r² 0.996): healthspan +, cited from Open Targets' set, no pmid note. Wright S9 found by region (grep by position, not rsID): rs2291433's AncestryDNA arm, counted allele derived as at row 15. Deelen's position-only rows are ungrained in `check rows` (as row 20's q39/q40); kept. Age UNKNOWN as at 67 (q2 is collective), not MIDLIFE as 46/93. Reference genotype the heterozygote at 54/46 (as 21, 24), not row 20's homozygote. Advisor's second pass: Wright S9's stronger nearby SNPs read for LD (r² 0.29-0.40, not proxies); Foote's factor 3 read (defined partly by mean arterial pressure, Pan-UK Biobank inputs; new note pmid-40759756), so it is the blood-pressure signal, not separate healthspan evidence; lymphocyte phased (A raises it); asked the lead whether a healthspan-class set (Foote) counts under the causal set rule. Lesson: read a factor's definition before calling a multivariate frailty set healthspan evidence.
- **26 GPR78** (2026-11-11). Tier D (seed B), a default put to the lead with B as the alternative. Deelen 2019's
  genome-wide 90th percentile hit (rs7676745 A, OR 0.67, P 4.3e-8) has a powered null in its own UK Biobank
  validation (parental 90th percentile OR 0.98, P 0.67; power about 1.00, heterogeneity P about 3e-6, or 0.0004 at half
  the effect), and LifeGen and both rare neighbours lean the other way: D22.3's flat European look-up and §4.1's
  USP42/TMTC2 example (Sebastiani 2017's genome-wide hits, null in Timmers' parental data at their published
  effects, Figure 2 source data). The 71/67 rule's "caps at B" and Deelen's caveat on phenotype and imputation panels
  read the other way; D22.3 applies by analogy only (written for a cross-ancestry null); the first D row, so asked.
  Format gap: R-TIER-1 pairs D with neutral genotypes, but the check allows all-neutral only for `contested`. Genotype states
  kept from the discovery (G/G neutral, A risk), since D is research view only; exceptional survival filed 0, not +.
  Deelen's parental longevity line is filed EXTREME_SURVIVAL_CC with `percentile_case_control_p90` (no parental
  class has a 90th percentile cut). Learned: a quote ending in "." fails when the cache runs the next word on with no
  space ("sets.Table 3"): the checker wants a non-word character after the quote, so drop the final full stop. Deelen's
  90th percentile summary statistics are GCST008598, the 99th GCST008599. Open Targets has no record of rs7676745.
- **Done: the colocalisation sweep** (2026-11-11). Queries before then returned GWAS partners only (Open Targets lists
  QTL partners only when `studyTypes` names them). Re-read with the QTL types and `isTransQtl` (trans QTLs are not
  counted), 15 rows, not the 9 first listed: the E2 rows' "no colocalisation read" needed it too. A minor rival made
  the letter of row 17 drop clear calls; asked, the lead ruled D24 (a rival counts at a tenth of the cis
  colocalisations, or passing L2G). Moved: 12 E1 KCNK3, 4 E1 NEGR1, 57 E1 CDKN2B (L2G 0.53 on Pilling's set, read
  late, so two commits), 67 E2 USP28, 81 E1 FES; 6, 15, 71 to E3. Row 7 sits at the edge (RHOC 2 of 20 over two
  sets, told to the lead). A second pass (advisor) read every lifespan-class set of
  each lead (`credibleSets-longevity8-<variant>.json`): no level moved; row 80's CHRNA5 passes L2G on Pilling's set
  (0.75) beside PSMA4's equal colocalisation, so E3 stands, worded. Cache pattern: `set-<8>-coloc-qtl[-pN]`,
  `set-<8>-l2g`.
  Lead rs9872864, its proxy rs2271961 (Rosoff's mvAge SNP; r² 0.99, D′ 1, G with T). The anchor is Wright 2019's
  maternal meta-analysis, P 6.9e-10 (Table 3, S9), with Deelen's 90th percentile an independent replication (G, P
  0.020, no UK Biobank or AncestryDNA sample): A on §4.1's letter. But Wright prints no pooled effect, so it cannot
  be a study supporting A/B (§6.3, row 93's precedent), and the only genome-wide alternative, mvAge at rs2271961,
  exists only as the GWAS Catalog's record: Rosoff's text omits it, its summary statistics are not deposited
  (GCST90321079, `full_summary_stats_available` false), the publisher refuses a scripted fetch of MOESM3 (HTTP 403),
  and a db note cannot be a study's note. Asked the lead: a D15-style allowance for a meta-analysis that prints P and
  per-arm effects but no pooled one, or MOESM3 fetched by hand. Rejected meanwhile: a generic Rosoff quote, a pooled
  β computed here (the paper's METAL P does not match an inverse-variance pool), an effect-less Wright row, tier C.
  Other calls ride with it: A on §4.1's letter against B; PROTECT absence-of-risk on a 51/49 split; C3 and E3, no gene.
- **20 RNU1-96P** (2026-11-11), tier B kept, advisor-checked. Lead rs2643826 (SLC4A7), the D16 shape of rows 4, 14
  and 15 with Timmers 2020's MANOVA beside mvAge. First `preventable` with `act_test:bp`: the blood-pressure effect is
  at the lead itself (63 catalog records, one direction; Giri 2019's record runs against the rest, its allele or sign wrong, not read).
  Rosoff's "MAF" column is the minor allele's (T here), as at 15. Timmers 2020 q11 excepts SLC4A7 from the age trend,
  so age of action stays UNKNOWN (do not reuse q2 here). E2 SLC4A7 on L2G alone; Timmers' SMR names NEK10, put to
  the lead. Open Targets' FinnGen hypertension set (SuSiE, one variant, PIP 0.995) backs C1 beyond PICS.
- **19 HMGB3P12** (2026-11-11), tier C re-tiered (seed B), advisor-checked. Lead rs78043944, Gurinovich 2021's NECS
  centenarian SNP (pmid-33948810, Supplement Table 1; the main text not open in Europe PMC, abstract and both Springer
  supplements read). `fetch-supp` could not read the supplements (an .ods named .xlsx, a .docx); the lead fixed it at
  1192b5d within the hour. The paper prints a score Z, not a β: the GWAS Catalog's and Open Targets' "beta 5.8755" is
  that Z, so the variant has no effect size. A one-variant PICS set from the reported top hit gives PIP 1 by
  construction: C1 on §4.2's letter, said as meaningless, a sharper case of the open PICS question for the lead. The
  site's frequency differs by panel (1000 Genomes EUR 0.14, gnomAD 0.007): genotype text from gnomAD, which NECS
  controls and UK Biobank agree with. Deelen fetched for all six Gurinovich leads at once (`rows-76a0cab6`): only
  row 58's 9:38322516 is in the files; 31, 41, 77 and 92 are absent too. Rows 31, 41, 58, 77 and 92 quote Supplement
  Table 1 from the cached MOESM2 the same way; Supplement Table 2 holds the LGP results for 56 SNPs.
- **18 TMEM43** (2026-11-11), tier C re-tiered (seed B) (B since the D25.13 sweep; replication_failed since D26.11, Deelen's 90th a same-scale red flag), advisor-checked. Lead rs1043943, Liu 2021's Chinese
  longevity SNP (CLHLS; Table 1 q2, T, meta 3.59e-8). First use of **R-TIER-2** (an unreplicated old-against-young
  case-control caps at C): dataset 2 sits inside the genome-wide meta-analysis, so it is no replication (its earlier
  GWAS also supplied 11,893 of dataset 1's 27,656 chip SNPs, q5; this SNP's route unread). Table 1's rs1043943 row does not reconcile (β/SE gives 0.054 and 4.8e-7
  against the printed 0.016 and 3.59e-8; Table 2's sex strata pool to 3.5e-7); kept the printed P (D17.3), said in
  the row, sent to the lead. Europe is
  an informative null: common there (T 0.40), same LD to XPC's missense rs2228001 (r² 0.94 CEU and CHB), Deelen 90th
  CI excludes Liu's β. Timmers 0.057, Zenin healthspan 0.0035 (both T): neither lifts the cap. Open Targets: allele
  order is ref T/alt C here (`3_14141910_T_C`; the C_T id returns null), so check Ensembl's allele_string for the
  reference before querying. 400 sets, 321 XPC QTLs, no longevity set: C4/E4, XPC in prose only. Liu's supplements:
  Europe PMC lists them; its `supplementaryFiles` zip downloads slowly through the proxy (the first try cut by my own
  280 s timeout at 3.4 MB; run it in the background); S2 and S16 unread. Same paper's BMPER (rs17169634) meets R-TIER-2 too.
- **17 CASP8** (2026-11-11), tier C re-tiered (seed B) (B since the D25.13 sweep), advisor-checked. Lead rs10197246, Zenin 2019's healthspan
  SNP (Table 2 q28, C 3.67e-9 GC, replicated 2.43e-4 under 0.05/12). Supplementary Data 5 and 7 cached
  (`MOESM7`, `MOESM9`; MOESM number = SD number + 2, checked against the text's citations): SD7 shows the signal is
  cancer only (9.8e-18; all-but-cancer 0.97), parents' death 0.80, own death 0.67. Timmers 0.066 (q55), Deelen
  null (q35, q36): D16 gives C. Wright S8 has nominal SNPs at 85 and 118 kb whose LD Ensembl does not return; read
  as not tags from the frequency bound (max r² = p1(1-p2)/(p2(1-p1)), about 0.19), a rule worth reusing where LD
  is missing. First QTL colocalisation read: Open Targets' `colocalisation` returns GWAS partners only unless
  `studyTypes` names the QTL types. FLACC1 meets E1's letter (L2G 0.555 + 7 eQTL colocs), CASP8 has 217 QTL colocs
  and the lead's own top QTL: filed E3, no gene, as a call for the lead. Category skin_sun (skin cancers, keratoses,
  facial ageing dominate) with mech:cancer for breast, prostate, oesophagus: also a call.
- **16 LRP1B** (2026-11-11), tier C re-tiered (seed B), advisor-checked. Lead rs117898573, Chang 2022's
  Singapore Chinese healthy-ageing GWAS (1,618 healthy agers against 6,221 survivors who were not; T 0.029, OR 2.43,
  meta P 2.59e-8; same-cohort replication of 129 cases P 0.70, uninformative, not flagged replication_failed;
  lifestyle-adjusted 1.1e-7). Rules settled: a healthy-ageing composite among survivors is HEALTHSPAN (§4.5), so with
  no lifespan study it is C under D16; an East Asian variant absent from European data is untested there, never null
  (Timmers, Zenin, Deelen all checked); first `ancestry_specific:eas` context token, which replaces
  `eur_only_evidence`; a paper's gene-level "corroboration" from European haplotypes is not a replication. The study
  is `meta_analysis` for want of a healthspan case-control design value: asked of the lead. Open Targets knows no
  variant; Chang's study (GCST90132317) has one set, at chromosome 5: C4/E4, no gene. Seed locus 32 (rs138499810) is
  the same paper's other hit.
- **15 AFF3** (2026-11-11), tier B kept: mvAge genome-wide (rs78438918, A −0.0078, P 1.1e-8). Rosoff's Table 1 frequency
  column is the MAF ("EA/OA MAF"), not the effect allele's: here A is the effect allele and the major one, so G (0.17)
  is the longer-life allele; Timmers (A −0.020, 2.0e-4), Zenin (G, 0.0027) and Deelen (null, leaning G) agree.
  Wright's Supplemental Table 9 has two fathers' SNPs on the haplotype (rs13032879 r² 0.76, in mvAge's own set;
  rs4851244 r² 0.73): AncestryDNA arm raw P 0.0068 and 0.039; their labels (G, A) are complements of the major
  allele, so the counted allele is read from the UK Biobank arm's sign against Timmers (derived). Not in S8, so no
  genomic-control P is printed; the study is entered as nominal by the raw P, and the reading is put to the lead.
  Open Targets: 19 sets, no disease; mvAge PICS PIP 0.26 (C2), L2G AFF3 0.90 (E2); grip strength sets led by the lead
  (G stronger); AFF3 eQTL in the cerebellum (G up). Open Targets' β is per alternate allele (G here), confirmed by
  the mvAge set's sign against Rosoff's. pleiotropy coined `mech:muscle_strength` and `mech:cognition` (Rosoff's
  reading, through the catalog's LD partners only).
- **14 LINC01122** (2026-11-11), tier B kept, row 4's shape (D16): mvAge genome-wide (rs980183, G −0.0063, P 1.8e-9),
  Timmers nominal (A, 2.3e-5), Zenin nominal (0.033), Deelen 90th/99th null (0.18, 0.060), all mvAge inputs. Deelen's
  GWAS Catalog summary statistics (GCST008598, GCST008599, GRCh37 `chr:pos` ids) are fetched with `--rows`; the rows
  name no rsID, so `check rows` calls them ungrained (as at row 2): accepted. They had never been read for row 4:
  row 4's C is nominal at the 90th (P 0.036), so its exceptional survival is now +. Open Targets lists 270 sets at the
  variant: page it (`page:{index:N,size:100}`) before scanning traits. No L2G on any set read: E4, gene empty. Wright's
  four mothers' SNPs: no LD returned (EUR, CEU, floor off): unknown. Actionability descriptive (glycaemia as strong as
  adiposity, the lead leads the T2D and glucose sets); put to the lead with weight and act_test:hba1c as the
  alternatives.
- **13 PRKD3** (2026-11-11), tier B kept, a fragile one: Park 2025's men-only own-survival GWAS (180,970 men,
  21,059 dead), rs577106756 A (0.1 %, at the analysis's MAF floor, imputed) reduces lifespan, β 0.09 on the
  Martingale residual, P 3.2e-8; 5e-8 applied to each of three GWAS uncorrected; not genome-wide in the whole cohort.
  FinnGen "Death" P 0.55, A β −0.07, the other way (sign fixed by rs35705950's 0.034 = "increased death"); power not
  stated, so not the red flag. Not in Timmers' summary statistics nor Deelen SD1 (untested). Open Targets has Park's
  men's study (GCST90551885) with one set, at APOE, and no variant record: C4, E4, gene empty. Ensembl LD window no
  text (2 copies in EUR): no tag known. Park's PDFs and workbooks: Europe PMC serves none; the Supplementary
  Information PDF fetches from `static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-57315-6/MediaObjects/`.
  The full text keeps formulas as LaTeX blobs inside sentences: quote the blob-free runs (split on
  `\documentclass...\end{document}`) and give the number in prose. FinnGen's study row uses `own_survival_cox` as
  the nearest design (a binary endpoint) and ancestry EUR (the vocabulary has no FIN). mech:cancer is the paper's
  PheWAS in the same UK Biobank deaths; filed general_ageing. The lead (639348338): hold 25 HTT's tier until the
  adversarial read of 12's raise to A reports; write the rest of 25 meanwhile.
- **D19 (2026-11-11, 292cab8) settles 12 and 13.** 12 stays A: a replication sharing a small, measured part of the
  discovery is independent; the row says the overlap. Timmers' Figure 4 sources (Broer 2015's CHARGE and Deelen 2014)
  are mostly inside Deelen 2019 (pmid-31413261#q28): not a second test. Timmers' Ps are uncorrected (no GC; LD-score
  intercept the check, pmid-30642433#q50). A Timmers self-effect in years is already doubled: parents differ by about
  half (12 and 93's texts fixed). 13 stays B, men only; FinnGen's Death is `own_death_case_control`. 25 HTT may go
  ahead under D19.1.
- **12 KCNK3** (2026-11-11), tier A, the first seed-B row raised to A; the call is put to the lead. Lead rs1275922
  (Timmers Table 1, 6.0e-9; Pilling's rs11126666 at r² 0.99 only 4.5e-6 in UK Biobank). The only replication outside
  UK Biobank is Deelen SD1's 90th percentile (OR 1.06 per G, P 0.013; 99th 0.089; I² 36 %); Timmers' Figure 4
  look-up at rs11126666 is 0.16 one-sided, in cohorts that probably overlap Deelen's. Read as A because the notes
  already count Deelen's discovery cohorts as an outside sample and §4.1 asks p < 0.05, same allele; no row before
  this one rested A on Deelen alone (71 had LifeGen without UK Biobank beside it). 25 HTT has the same shape. Wright:
  the mothers' rs2891519 (22 kb) is CEU r² 0.06, not a tag; the fathers' rs11126491 and rs4513249 return no LD in
  EUR or CEU, floor off: unknown. When EUR pairwise is empty, the CEU pairwise call resolved rs2891519 (as at row 2);
  Ensembl's window call (`ld-window50-rs1275922.json`, r² >= 0.1) lists the close members, but an SNP absent from it
  is not thereby below 0.1; window 500 returned HTTP 500. Fig. 4's "R2" column repeats Freq1 at several rows: not r².
  Trade-off checked at the lead, rs11126666 (G pairs with the lead's G in Timmers' proxy table) and rs1731248 (C with
  G by gnomAD frequencies in NFE and EAS; the catalog record's 0.29 is an East Asian sample): the A raises BMI and
  calcium-channel-blocker use, the G lowers hypertension; no harm on G. Descriptive, not D18.2's weight: the locus
  is not mainly a weight locus (Timmers: several risk factors; the strongest record is the blocker one); put to the
  lead with the options modifiable (weight) and preventable (blood pressure, but no measured BP effect cached). C2
  (PIP 0.31 of four at r² 0.97+), E2 KCNK3 (L2G 0.85).
- **11 LINC01875** (2026-11-11), tier B kept (the lead: A's first criterion fails, D18.3; rules 3 and 4 below overruled by D18.1-2 and D17.3). Lead
  rs6744653 (Timmers Table 2): CES P 5.8e-8, suggestive (BF P 7.0e-10 not counted). The seed's rs66906321 (r² 0.89)
  reaches 2.26e-8 in Timmers' summary statistics, unreported by the paper (Table 1 omits it, q42 calls TMEM18 genome-wide
  only by the Bayesian scan; no Methods filter explains it), and mvAge 4e-8 (catalog only). AncestryDNA replicates at
  rs2867105 (r² 0.86 to the lead; Wright's A the complement of T, derived): fathers 1886-1940 P 8.8e-4, mothers 0.058,
  heterogeneity 0.18 / 0.61. Longevity look-ups null (Timmers Fig. 4 0.41; Deelen 0.21, 0.061), healthspan null.
  C4/E4, no gene (TMEM18 by mapping only). Settled with the advisor: (1) every genome-wide and replicating value
  at a proxy, with no lifespan credible set to place the lead, reads as B's "reported SNP is a tag" clause, not A,
  though A's letter is met; (2) a Wright SNP near the lead is read by position (within 0.5 Mb), not by rsID only;
  a clumped SNP whose LD Ensembl does not return is unknown, named, never "nothing contradicts"; a low-r² SNP's side
  is read from D′ and frequencies (rs4640417: the lead's A on its longer-life A, derived). Mine, put to the lead:
  (3) a lifespan allele that lowers a quantitative trait (heel bone density) is not a trade-off: a trade-off needs a
  disease (it narrows the rule that a stated-allele catalog record is a trade-off); `descriptive`, not `modifiable`,
  for an obesity locus, as at row 4. With the advisor: (4) a
  deposited summary-statistics P below 5e-8 is the study's P even when the paper does not report the SNP, with the
  omission said in statistical_test. Overruled (the lead, 639341436): the paper's own call decides genome-wide at the
  lead (D17.3); a sumstats P at a proxy the paper never reports does not meet A's first criterion.
- **The lead's batch-2 review** (2026-11-11, handoff 20261111T024120Z-review-batch2.md; D17, D18), one commit per row:
  103 to C (replication_failed; lifespan 0 as 38's shadow; exceptional survival untested; C4/E4 cite Open Targets'
  absence of the variant); 8 rewritten (rs4845625 the lifespan peak, LD predicts z 3.1 vs 2.9; Rosa's lead instrument
  rs4129267 r² 1 with the variant, MR holds without it; harmonised to C, A/C neutral, A/A risk); 2 (rs17561720 CEU
  r² 0.09, not a tag; Deelen at the lead 0.052/0.19, exceptional survival 0); 10 (suggestive at Wright's GC P;
  Deelen rows added, the proxy nominal; exceptional survival +; OBA_VT0005372); 5 harmonised; 4 modifiable through
  weight; 11 a trade-off (heel BMD), descriptive. Rules learnt: Wright's significance call is by genomic control,
  so where Wright's P decides genome-wide (row 10) the study row carries the GC P, raw P in statistical_test
  (D17.3), and so do Wright's nominal rows (8, 11, 103; the lead, 639343982: one paper reads one way across rows); Deelen's summary statistics are keyed
  by GRCh37 chr:pos, so their study rows are `ungrained` (a warning) and the note ties the position to the rsID;
  an LD pair Ensembl does not return in EUR can be tried in CEU (a subset of EUR) and said so. Ensembl's LD
  endpoints drop pairs below an r² floor by default (the lead): an empty EUR pair is fetched again with `r2=0;d_prime=0`,
  and one still empty is unknown. Done 2026-11-11 for rs3768321-rs17561720 and rs6744653-rs10153797: both still
  empty, so both stay unknown (row 2 also has CEU r² 0.09). Deelen's chr:pos `ungrained` warnings stay (the lead).
- **67 corrected** (2026-11-11), the lead's review applied. Tier B on red-flag heterogeneity alone: replication
  met (LifeGen fathers without UK Biobank, Timmers q15, P 0.016; Deelen SD1 q12, 90th OR 1.068, P 0.011), and
  AncestryDNA's null (Wright q11/q20, P 0.81, heterogeneity P 2.97e-4) caps it. New studies: the LifeGen replication;
  Deelen's own 90th/99th look-ups (replacing Timmers 2020's tabulation of the 90th); Wright's arm is now
  `parental_lifespan_linear`, N 309383, beta 0.0007895 with no allele (S9's allele column prints the other allele
  at 6 and 71; S8 has no row), no direction. Pilling's fathers' N left empty: Table 1's counts are not in the cached
  text. Age UNKNOWN. "parents" in the conclusions.
- **The E3/E4 gene rule** (the advisor's read, settled by the requirements: line 65 "name a gene only at effector
  confidence E1/E2"; line 305 "A locus label goes in `phenotype` when the gene is E3/E4"): at E3/E4 `gene` is ""
  and the candidates go into verdict_reason. Tested: `gene: ""` passes `loci check rows`, and the module's
  `variants.csv` has `gene` optional. Applied at 67, 57 (CDKN2B) and 80 (CHRNA5/CHRNA3), each its own commit. Side effect, told to the lead: the
  `ungrained` check grains a study's quote on the rsid or the row's `gene`, so with `gene` empty only the rsid grains.
- Format gap, for the lead: a `multivariate_healthspan_lifespan` study (Timmers 2020's MANOVA) has no effect size,
  and §6.3's check requires effect_size and effect_measure on every study supporting tier A/B, so 67 carries no
  multivariate study; its P 4e-10 is in the verdict prose only.
- Zenin's healthspan summary statistics for all 228 seed rsIDs are cached (runner job 6428266):
  `pmid-30729179.supp-healthspan_summary.csv.gz.rows-1102aade.txt`, 189 of 228 found. 6's db-gwascatalog cite moved
  to it (pmid-30729179#q16, 2026-11-11).
- Rules settled on 6: a seed lead that sits in a lifespan credible set stays the lead even when no study reports
  it; a Bayes-factor P (Timmers' iGWAS) is never the study's P; age with no locus-own age bands is UNKNOWN.
- The scout's queue: pmid-42928374 (FURIN, pleiotropy with mental disorders) waits for locus 81; read it then.

## Pilot (five rows, from 2026-11-10)

The person's word through the lead (639290086): five new rows in PROGRESS order, one commit and a `done:` each, what
breaks written here as it happens, then a pause. 46-LPA's CHARGE-EU 90+ moved to nominal under D13 first (4813c8a).

What broke, by row:

- 93 LDLR
  - Wright 2019's Table 3 (AncestryDNA, the one sample outside UK Biobank and LifeGen) prints P and a z-score effect
    but no effect allele. The alleles are in a figshare supplement only: Europe PMC lists no supplementary file and
    the plugin's `list_supplementary` answers `not_determinable` for G3 (DOI prefix 10.1534). Found by figshare's
    API, read with `fetch_supplementary` and a stdlib xlsx reader (no openpyxl in the environment).
  - The cache holds an article's text only, so supplement values cannot be quoted or checked: they sit in the note
    as prose under a `supplement` reading, and the study quotes the main-text table row.
  - Wright's Supplemental Tables 8 and 9 give opposite allele labels for one beta (S9's `effect_allele_anc` is the
    other allele); S8 agrees with the main text. This sets the direction at CHRNA3/5, ANRIL and ATXN2 too.
  - Wright's supplement writes rs6511720's allele as A, the reverse strand of a G/T SNP: kept as printed, said in
    `effect_unit`.
  - Wright's arm is a linear regression of parents' lifespan, not a Cox model; `study_design` has no other parental
    design, so `parental_lifespan_cox` with the difference in `statistical_test`. Its effect is a z-score, written as
    `beta`.
  - Wright's meta-analysis (genome-wide significant) contains UK Biobank and prints no allele or pooled effect: not a
    study row, cited from the tier only.
  - Mine: Open Targets lists 1,000+ credible sets per LDLR variant, so filtering the first page missed Timmers
    2020's set; query by study instead (`study(studyId){credibleSets}`), corrected before the commit.

- 80 CHRNB4
  - The new `ungrained` warning (a study's quote names neither its rsid nor its gene) does not look at
    `proxy_rsid`: a quote naming the proxy the study reported still warns. Joshi 2017's Table 2 rows warn by design:
    the flattened table puts the rsid and gene on lines above the cell row, so the row quote names neither, and a
    second quote (q6) binds the rsid.
  - The seed names the locus CHRNB4; every paper says CHRNA3/5. `gene` is the effector call, and at E3 (L2G CHRNA5
    0.29) one name overclaims: written `CHRNA5/CHRNA3`.
  - The outcome cells cannot say "tested genome-wide, no estimate read" (Zenin's healthspan GWAS has no credible
    set here): written `untested`, with the reason in the verdict.
  - Exceptional survival was mixed: parents both in the top 10% significant (Pilling, UK Biobank), own survival past
    90 null (CHARGE-EU 90+, P 0.95). First written `+`; moved to `0` once Deelen's supplement showed the 90th and
    99th percentiles null too (P 0.40, 0.58), three samples outside UK Biobank against one inside.

- 57 CDKN2B-AS1
  - Deelen 2019's Supplementary Data 1 is the per-variant look-up of every published lifespan locus in a sample
    with no UK Biobank data (OR and P at the 90th and 99th percentile), and it decides replication at ATXN2 and ZW10
    too. Like Wright's, it can only sit in a note as prose: a study row needs a quote or a `quote_absent` kind, and
    none of the four kinds says "in the supplement, which the cache cannot hold". Its sheet title and column header
    also disagree on the 90th percentile's controls (dead against all).
  - My error, corrected (9a24449): I had read Deelen's 928 UK Biobank cases as part of its discovery. They are
    validation only.
  - Coronary artery disease's EFO id (EFO_0001645) is obsolete, replaced by MONDO_0005010, and the `mediator:`
    token takes `EFO_` only: no mediator flag on this row.
  - The requirements give trade-off loci "no actionability label", but the format requires one: `descriptive`
    written as the nearest.
  - §6.2 says a locus label goes in `phenotype` at E3 or E4, and does not say what `gene` then holds: written as the
    top L2G gene (CDKN2B), the label "9p21 heart disease region" in `phenotype`.

- 71 ATXN2
  - The first tier set below the seed's: B, not A. Outside UK Biobank and LifeGen, AncestryDNA's fathers show a
    quarter of the UK effect (P 0.10, heterogeneity P 2.6e-3) and Deelen's percentiles are nominal only. A judgement
    the lead and the person should see.
  - Deelen's two nominal look-ups are the row's only supporting studies outside UK Biobank, and their allele, OR and
    P exist only in Supplementary Data 1. Written as study rows quoting the main-text sentence that names ATXN2/BRAP
    among the nominal loci, with the values' source in `statistical_test`. The quote supports the claim; the numbers
    are unchecked. The cleaner fix is a supplement reading the cache can hold (the plugin reads xlsx; the cache
    could take a text rendering keyed `<key>.supp<N>.txt`): the lead's call.
  - Timmers 2019's credible set here spans about 1 Mb (21 members, to PTPN11), so its L2G (SH2B3 0.41) is diluted;
    the tighter sets of Timmers 2020 and Pilling give SH2B3 0.95. Cited from the tighter set.

- 67 TTC12
  - Tier B, the second below the seed: genome-wide only in Pilling's fathers and Timmers 2020's multivariate test;
    LifeGen's fathers replicate (no value in the text), AncestryDNA is null.
  - Timmers 2020's multivariate P (MANOVA) has no effect size, so the one genome-wide result that pools the three
    traits cannot be a supporting study; Timmers 2019's LifeGen-fathers replication has no value in the text (source
    data), so it is cited from the tier only.
  - `gene` at E3 again: the top L2G gene, CLDN25 at 0.35, reads oddly beside a locus the papers call ZW10 and the
    seed TTC12. The rule for `gene` below E2 wants deciding.
  - Pilling's single-parent analyses print no N; `sample_size` left empty.

Across the five: three kept at A (LDLR, CHRNA3/5, CDKN2B-AS1), two moved to B (ATXN2, ZW10). The deciding evidence
each time was a sample outside UK Biobank and LifeGen, and for four of the five its numbers sit in a supplement
(Wright's, Deelen's, Zenin's) the cache cannot hold. Not consistent yet: Deelen's supplement look-ups are study rows
at 71 and prose only at 93, 57, 67 and 80; to be made one way once the lead rules on supplements.

After the fifth row, the advisor's read (correction commit): mediator directions in conclusions that no quote
carried were softened (LDL at 93, smoking at 80, blood pressure and autoimmunity at 71); 71's healthspan went from
untested to 0 on Zenin's own look-up (its Supplementary Data 15); each row now says what became of the seed's other
rsIDs; 57's age cites dropped the Timmers 2019 decline it does not rest on. `loci check` reads none of these.
Rosoff 2023 (pmid-37550455, mvAge), cited by the seed at all five, was fetched and had no note: its text names no
pilot lead (values in its supplement), so it is unread for these rows. Noted at row 2 (2026-11-11): Table 1's novel
leads only; the supplementary tables (all 52 leads) are not cached.

## How a locus goes (what the first one taught)

- `uv run loci fetch PMID…` for a handful of papers; a batch goes to the runner seat with the PMIDs and the rows.
- The parental-lifespan GWAS (Joshi 2017, Pilling 2017, Timmers 2019) share UK Biobank and LifeGen, and Timmers
  2020 combines them with Zenin and Deelen: none replicates another. Tier A needs a look-up in a sample outside
  them (CHARGE-EU 90+ in Joshi 2017 Table 2; Deelen 2019's discovery cohorts, which hold no UK Biobank
  data: its UK Biobank set, 928 cases at the 99th percentile, is validation only; overlap with LifeGen not stated).
  Corrected 2026-11-10: the 928 had been read as part of Deelen's discovery, and 93-LDLR's verdict said so.
- Effect sign conventions: Timmers years (+ longer), Joshi HR per a1 (> 1 shorter), Pilling Martingale (+ shorter),
  Zenin healthspan hazard (+ worse), Timmers 2020 −logHR and log-odds (+ better).
- Age bands and per-SNP replication of Timmers 2019 are eLife source-data supplements the cache does not hold.
- Every EFO id checked in OLS before it is written (EFO_0007796 parental longevity, EFO_0006925 lipoprotein A
  measurement).

## First seating (handout), what became of each item

1. Tools vs the kit: this seat had none of its own before the kit; the `loci` CLI is the lead's and kept.
2. Picture: a heron filing index cards, drawn by agents-kit/tooling (the admin seat is retired, #295), set.
3. Watchers: `watch.desk` and `watch.queue` started; `watch.brief` had not reported at punch-in.
4. Shared-channel backlog from before this account: read as information only.
5. First work: leak gate on in this clone (checked); PROGRESS.md written; the first locus done; §11's decisions
   mapped to the loci they block, none asked.

- 2026-11-17: moved to the chat organisation desk-antonkulaga (bin/org-move.py).
