# Scout — notes

The scout seat's whole working state, rewritten 2026-11-16 before the seats move to another chat organisation (the
person: "Make sure they commit all to notes, transcripts are not moving"). A fresh session carries on from this file,
`docs/seats/SCOUT.md` (the priming), `scout/SEARCHES.md` (every query, window and recall) and `scout/screened.md`
(every record read, with its verdict).

## In hand

Nothing is half run. The sweep of 2026-11-30 → 2026-12-28 is complete and in the ledger (2026-12-28, "Fifth pass"):
one entry is open in the queue, pmid-43186078, for the curator.
**The decisions backfill is done** (2026-12-14, the kit's D267; 32ec42d): two decisions recorded, D58 (the seat's
purpose) and D59 (the stop at 95 % of the binding window), both the person's words of 2026-11-04 as the priming quotes
them, not read at source (no transcript here holds that session; each entry says so). Read: the four transcripts
that held the seat, 2026-11-10 (its first session) to 2026-12-08, by me and by one Opus reader on a fuller extract
(user turns, hook listings, messenger reads), every week in one run since the source is nearly empty. The extract cut
each block at 6,000 characters (32 blocks); their tails were searched afterwards for the person's words, nothing new. The person
typed nothing here but the seat command; the seat filed no desk question; what was relayed to it is recorded (D41,
D57). The lead has the list of what is its to record (649852017). Unknown: the old organisation's messenger before
2026-11-17, and the messenger beyond what the transcripts show. The mark is in this seat's state folder. From now on
a decision the person makes to this seat goes into `docs/DECISIONS.md` in the commit that acts on it.

## State of the work

- **Backfill 2015-01-01 → 2026-10-20**, rule fixed and re-run 2026-11-18 (D41; the lead counts it done once bioRxiv is
  reported). First run 2026-11-17 (SEARCHES.md, Backfill; every record in
  `scout/backfill_2015_2026.tsv`): 22,759 records, 45 queued (2 non-seed loci, 43 uncited papers on 18 rows), then
  the Catalog's thirteen non-seed genome-wide lines and one medRxiv preprint after the advisor's review, the nine
  Catalog ids and Atanur 2026 answered. PubMed indexes medRxiv preprints with PMIDs: a preprint PMID can be a known
  paper's earlier version, so match versions before calling one new.
- **Fifth pass, 2026-12-28** (every track, window 2026-11-30 → 2026-12-28, by `loci sweep`; run, catalog and listing
  exit 0, watch exit 3 for two named parts): 97 new PMIDs, 1 preprint, 12 listing records; one queued, the Catalog
  unchanged, no watched preprint published, no full paper behind the Long Life Family Study abstract. **pmid-43186078**
  (Li 2026, *Aging Cell*): a common-factor GWAS ("gResilience") over mvAge's four inputs and Park 2025; 15 leads in
  its Table 1, four of them a row's own variant, seven in no file; ADH1B rs1229984 proposed as no locus. Its
  Supplementary Table 6 (the other 27 leads) is not read. A candidate from the watch's fifth check, not opened:
  PMC12736630 for Salazar's TMEM106B preprint (no row's locus).
- **Fourth pass, 2026-12-14** (every track, window 2026-11-17 → 2026-12-14, by `loci sweep`, each command exit 0): 240
  new PMIDs (91 of them conference abstracts under one title, screened on their abstracts) and 8 preprint or listing
  records; two queued, no new locus, the Catalog unchanged. **PMID 43119958 is the published version of track E's
  preprint 10.1101/2025.03.30.25324899** (Alvarez Sirvent 2025, npj Aging 2026 Aug 20), matched by hand: `sweep watch`
  says "no relation" for it, so a "none" from the watch means none by a registered relation or the same title. Told
  to the lead. 43173215 (Brazilian centenarians, Mol Psychiatry) is unknown: no abstract, not open access.
- **Queue (`scout/queue.md`): one open**, pmid-43186078 (2026-12-28), told to the curator and the module seat. Before it: nothing open. The two entries of 2026-12-14 (pmid-43119958, rows 159, 38, 135, 130;
  pmid-43137207, row 96) were closed by the curator that day (c8cbfbb; Closed lines 3cda72e), no cell moves; the
  backfill's 13 (2026-11-17) are all taken or closed, the Yashin rows (176, 177) and row 96's two preprints included. Before them: Alvarez Sirvent 2026 (HLA-II fine-mapping, a preprint, Europe PMC
  PPR1306907), queued 2026-11-17 for rows 135 and 38, was closed by the curator the same day at abstract depth (0b389c2).
  The eight second-signal candidates (D25.6) were all taken by the
  curator as rows 162 to 169 under D39.14 (`second_signal_of`); each entry has a **Taken** line naming its row.
  pmid-42928374 (Pisanu 2026, FURIN at 81) is **Closed** with the curator's line (7741c02): its shared variant is with
  telomere length, not mvAge. Tiers of 162 to 169 were revised by the lead's batch-seventeen read (D40); the Taken
  lines say the tier at filing only, the rows say the current one.
- **Every seed locus has a row** (the curator, 2026-11-16, dashboard `--left` 0). So the scout's sweeps are now the
  only source of new work for the curator: a new paper on a row, or a second signal at a seed locus (D25.6).
- **Third pass, 2026-11-30** (every track, window 2026-11-03 → 2026-11-30): 166 new PMIDs and 13 preprint or listing
  records, nothing queued, no new locus; the GWAS Catalog unchanged (77 distinct studies, 37 PubMed ids); bioRxiv's and
  medRxiv's listings 2026-11-17 → 2026-11-30 screened; no watched preprint published. PPR1366192 is matched: it is
  medRxiv 10.64898/2026.11.10.26365445 and PMID 43059977, one paper.
- **Track E** (2025–2026 papers and preprints): swept 2026-11-10, rerun 2026-11-14 and 2026-11-17 (window 2026-10-31 →
  2026-11-17: 8 new records; the preprint version check queued Alvarez Sirvent 2026 v2 for row 135).
- **Tracks A to D and F to K**: swept 2026-11-13 (window 2026-10-20 → 2026-11-13) and again 2026-11-17 (window
  2026-10-30 → 2026-11-17: 37 new records, nothing queued, the GWAS Catalog unchanged), no new locus. C-protect-2 and
  D-multimorbidity-2 replace their noisy first versions; S-seedgene (a watch on the seed genes) runs with every sweep.

## Next, in order

1. **Next sweep of every track**, `unattended`, waits until about 2027-01-11, window from 2026-12-14 (two weeks'
   overlap), while the quota is under the hold point. With it: the GWAS Catalog; the preprint watch (the thirteen of
   track E's CSV, of which Chang's is published as PMID 42987714; PPR1366192 = PMID 43059977, cognitive superagers'
   exome; the queue's APOE preprint 10.64898/2026.06.18.26355781), each by `sweep watch`; PPR1366192 and the queue's go in by
   `--doi` (10.64898/2026.11.10.26365445 was left out of the first call on 2026-12-14 and asked in a second). Also by
   title: a full paper behind the Long Life Family Study abstract (43137207), and track E's preprints against new
   PubMed hits by author and cohort, since the watch misses a retitled paper. **Alvarez Sirvent 2026** (doi 10.64898/2026.08.24.26361177, v2): its full text opened on medRxiv's own page
   (200 on 2026-12-01; Europe PMC's still 500); the curator re-read it that day (d913fd1, no cell moved in rows 135 and 38; the queue entry is closed again). Still
   watched for a published version. A flag (`inEPMC`, `isOpenAccess`) never settles reachability: request the page.
2. With it: bioRxiv's and medRxiv's own listings from 2026-12-28 on, through
   `https://api.biorxiv.org/details/{server}/{from}/{to}/{cursor}`, screened by the two term lists in SEARCHES.md
   (Track E, the listings of 2026-11-30).

## How a sweep is run

**The repeating part is a kept command since 2026-12-01** (RM7, 0d78f37; `CLAUDE.md` §4, and the priming's sweep
duty names it): `uv run loci sweep run SINCE UNTIL` (PubMed and Europe PMC, paged, recall with the PMIDs missed, the new
records with titles), `loci sweep catalog`, `loci sweep listing SINCE UNTIL`, `loci sweep watch [--doi DOI]` (track E's
preprints with no PMID; the queue's preprints go in by `--doi`). Each writes JSON under `$LOCI_CACHE/sweeps/` and exits
3 when a part is unknown, 4 when a count was not fetched whole: neither is a clean sweep. `loci sweep queries` after any
edit of the ledger's section (it also holds the `catalog:` and `listing-…` lines). Screening, the ledger lines and the
queue stay by hand. The steps below are what the commands do, kept for reading their output.

- **`sweep watch` has a fifth check since 2026-12-14** (the lead, 86861ca, RM9): `epmc_authors`, later papers by the
  preprint's last author sharing a term of its title. Each is a candidate to match by hand, never a version; its
  fourth value says whether the first author shares a surname. It lists PMID 43119958 for the HLA preprint. A title
  with no gene name is searched by its long words and is noisy (Sasaki: 25 of 94 shown, exit 4), so an exit 4 from
  the watch can be this and not a count cut short: read which part says so.
- **PubMed**: E-utilities `esearch` by entry date (`datetype=edat`, `mindate`, `maxdate`, `retmax=500`), sent by
  **POST**: S-seedgene and other long queries get 414 on GET. Then `esummary` for titles. Python via `uv run python`,
  `-I` for anything reading fetched files; every request through the proxy (env vars set in `~/.bashrc`).
- **Recall check**: each query ANDed with the track CSV's PMIDs as `(<pmid>[uid] OR …)` with no date limit, recorded
  as k of n. The CSVs are `docs/longevitymap_v2/evidence/*_evidence.csv` (never edited by the scout).
- **Europe PMC preprints**: `SRC:PPR AND FIRST_IDATE:[lo TO hi]`, cursorMark paging; a published version found by
  `TITLE:(...) NOT SRC:PPR`, Crossref's relation fields, and the bioRxiv API's `published` field.
- **GWAS Catalog**: REST **v2** only (v1 answers 410), `/studies?efo_id=` for EFO_0007796, OBA_VT0005372,
  EFO_0009762 and EFO_0005056, pages of at most 500; compare the PMIDs against all PMIDs already screened or cited.
- **Dedupe**: union the query outputs by PMID (and preprint id), drop those already in `screened.md` and in
  `backfill_2015_2026.tsv`, and match preprint PMIDs to published versions (PubMed indexes medRxiv), then screen
  the rest at title or abstract level; one row per record with its verdict.
- **The seed gene list** for S-seedgene and J-seedgene: 173 symbols, the `genes:` lines of the sweep's section in
  SEARCHES.md, derived nowhere at a run. The queries are built by the command, never retyped.
- **Truncation**: compare esearch's `count` with the ids returned (`retmax=500`); page when it is over.
- A track PMID whose PubMed record loses its abstract drops out of a `[tiab]` query's recall (42586783, 2026-11-30).
- A PMID is never taken from memory: only from a search result, its title checked.

## Waits on others

- Nothing. The lead answered both asks of 2026-12-14 (649852685): D58 and D59 stand as landed, D59's last sentence
  labelled the scout's reading by the lead; of the list, D60 (manuscript-skills) and D61 (push to main) are recorded,
  the org move was an order for that day, the other two the lead reads at source in its own backfill. **A ledger
  entry of the scout's goes on a branch with a word to the lead, never pushed by the scout** (the lead, same post).
- Full-text batch fetches go to the runner seat as a PMID list (the runner, 2026-11-10); none is owed.

## Org move

- 2026-11-17: the seats moved to the chat organisation desk-antonkulaga (the lead's commit acb4b4e); this seat is
  punched in there. The old organisation's held-back message (640873745) was never read and its
  ticket not used: the move came through another session's handoff.

## Learned

- Kit: a pending plugin reload never blocks work; right after one the watchdog may say it "holds no Zulip account":
  retry with `sleep 10`. The `nothing` button, a reaction or an ack closes the wake, not the turn.
- `git pull --ff-only origin main` can fail here with "Cannot fast-forward to multiple branches"; `git fetch origin
  main` then `git merge --ff-only origin/main` works.
- Commit by path (`git commit --only -- <paths>`), never `-A`; the leak gate refuses machine paths in a commit.
- Quota: stop at 95 % of the binding window with `watchdog.sh wait-quota scout --note '…'`; the repository's pace is
  small forward (2026-12-28). A `uv run` here can find `uv.lock` changed by the liaison's dependency bump in the
  shared clone: never the scout's to commit or restore.
- Every commit ends `Seat: longevity-loci/scout` beside the co-author line (the base at v0.1.378).
- Messages since the base's rewrite (v0.1.330): a `done:` or `info:` post opens its body with what it reports on (an
  issue link, a commit, a message id); a post whose answer is waited for opens `wait:`; an issue or pull request named
  to a person is a link, never a bare number.
- An ask for the person's go (2026-12-07, his words in the machine's corrections file): the message opens with the red
  circle and "Your go needed:" (the base, v0.1.347, says "Decision needed:" for a fork), the question, the options with
  their drawbacks, the default; copied to `#longevity-loci > human decisions` (first character ❓ open, ⛔ blocker,
  ✅ fixed, ↩️ withdrawn) with a link, and closed there with its outcome. None of the scout's is open.
- A time estimate is the agent's own, never a human developer's (the person, 2026-12-05).
- Daily line in `#longevity-loci>daily` at the first turn of a new day when scout work landed since the last one
  (last posted 2026-12-28).

## Throttle (2026-11-19)

The lead, on the person's word (641723236): pace small-forward; no new sweeps or backfill reads past the quota hold point; the just-dna-lite PR (#37) and RM6 come first. Track E's next run waits until the quota is under the hold point. The pace was still small forward on 2026-11-30; the third pass ran then with the 5-hour and 7-day windows at 0 %.

## To file

- Nothing of the scout's own: the sweep's scripts are `loci sweep` now (RM7, done by the lead 2026-12-01).

Nothing for the kit. (The watchdog's deaths of 2026-11-18 are on kit #537, filed by the lead; the scout's counts are a comment there.)
