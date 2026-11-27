---
name: claim-guard
description: "A runnable check that stops refutable claims about the GoldenFloat / GF-T ternary formats reaching a CV, a cover letter, a public profile or a post. Load before publishing or editing anything that describes the format -- resume, LinkedIn or hh.ru headline, GitHub profile, Habr or X copy, cover letters -- or when the user asks 'что можно говорить про формат', claim audit, 'проверь формулировки', overclaim, or why a benchmark number changed. Encodes the author's own rules of 2026-08-09: say 'fixed field beats tapered formats by 2.4-6.4x on a ternary network' (one path, XC7A200T, 18 formats); never claim the top rank on any leaderboard (int8 leads by ~3%), never attribute multiplier-freedom to the format (the network does that), never claim an FPGA decode advantage (32 LUT either way). Ships scripts/claim_guard.py with a self-test and explicit section-scoped suppression. Companion to social-command-deck, content-plan-engine, anomaly-register."
license: MIT
metadata:
  version: '1.0'
  baseline_date: '2026-08-10'
  author: gHashTag (Dmitrii Vasilev, admin@t27.ai)
  companion_skills: 'social-command-deck, content-plan-engine, anomaly-register'
  rules_source: '~/job-search/README.md, section "Про формат в резюме", dated 2026-08-09'
---

# Claim Guard

## Why this exists

On 2026-08-09 I pushed a corrected GitHub profile README. I verified the Zenodo DOI labels
and **did not read the claims sitting next to them**. Three were refutable in one line, and
the author's own notes had already said so the day before.

Correcting a citation while publishing an overclaim is worse than doing nothing: it lends
the page an air of having been checked.

## The rules — his, not mine

<!-- claim-guard: ignore-section — this section quotes the strings it forbids -->

~~Name: **TNF — Ternary Network Float.** Was `GF-T`, then `TEF` for a single day.~~

**RETRACTED 2026-08-10.** Measured in the `t27` repo: `GF-T` in **45 files** (235
occurrences, plus 122 of `GF-T16`); `TNF` in **0**; `TEF` in **0**. The codebase, the specs
and `conformance/FORMAT-SPEC-001.json` say **GF-T**. The rule enforcing TNF has been
disabled — it was firing on the project's own vocabulary and produced false findings against
t27.ai, `zig-golden-float` and the LinkedIn headline, all of which agree with the code.

**And the collapse was worse than the name.** This line recorded *one format with a rename
history*. The repo holds distinct artefacts: **GFTernary**, a 2-bit φ-valued code
(`GFT_ZERO=0x00`, `GFT_POS=0x01 → +φ`) in a `u8` container; **TF3**, 8-bit
`[S(1) E(3) M(4)]`, bias 3; **GF-T16**, the 16-bit activation format in the BitNet×GF-T MLP
work; and balanced ternary `{−1,0,+1}` in `specs/ar/ternary_logic.t27`. See
`anomaly-register` A20.

**Say:**

> A fixed field beats tapered formats by **2.4–6.4×** on a ternary network — one measurement
> path on XC7A200T, across 18 formats.

**Never say**, each with the counter-fact that kills it:

| Forbidden | Why it fails |
|---|---|
| "best-in-class" / "лучший формат" | **int8 is ahead by ~3%** |
| "0 multipliers" attributed to TNF | the **network** removes multiplication, not the format |
| "best for FPGA" | TNF exponent decode = plain binary decode = **32 LUT** |
| "≈3–5.5× vs tekum16" | superseded; the measured span is **2.4–6.4× over tapered** |
| "beats binary" | the comparison that holds is against **tapered** formats |

The advantage is real and narrow. Stating it narrowly is what makes it survive contact with
a reviewer.

## Run it

```bash
python3 ~/skills/claim-guard/scripts/claim_guard.py --self-test     # 6 cases, prove it fires
python3 ~/skills/claim-guard/scripts/claim_guard.py ~/job-search    # scan a tree
python3 ~/skills/claim-guard/scripts/claim_guard.py /tmp/ghp/README.md
```

Exit **1** on any `BLOCK`. Scans `.md .html .txt .tex .json .ts .tsx`, skipping `.git`,
`node_modules`, `_archive`.

**Run it before every outward-facing edit.** It costs a second and it is the only thing
standing between a rewrite and a published overclaim.

## Suppression is explicit, and that is deliberate

A rulebook has to quote the phrases it forbids, so the guard would flag the rules
themselves. The first fix I tried was pattern-matching lines that "look like" a
prohibition — that broke immediately: the prohibition list wraps across lines, and a
sentence of history ("was GF-T, then TEF") is legitimate.

Two markers instead, section-scoped and visible in the source:

```markdown
<!-- claim-guard: ignore-section -->   suppresses until the next  ## heading
<!-- claim-guard: ignore-line -->      suppresses that line
```

Heuristic suppression hides real claims by accident. A marker someone had to type cannot.

## What it found on first run — 2026-08-10

<!-- claim-guard: ignore-section — this section quotes the strings it forbids -->

| Surface | Result |
|---|---|
| **github.com/gHashTag profile README** (live) | **2 BLOCK** — "best-in-class", "0 multipliers". **Retracted and pushed**, commit `04bbac5`. |
| `~/job-search` kit — 11 files | 15 BLOCK, 44 WARN → **all corrected** |
| `cv/CV.md`, `cv_en.html`, `cv_ru.html`, `CV_verification_ru.md` | "best-in-class" / "лучшего в своём классе" in the headline of every CV variant |
| `notes/x_content_plan.md`, `linkedin_content.md` | the same claim seeded into 30 days of planned posts |

**Every CV variant led with the one claim that is refutable in a single line.** That is the
first sentence a recruiter reads.

## A caution from fixing it

<!-- claim-guard: ignore-section — this section quotes the strings it forbids -->

A blanket `s/GF-T/TNF/` plus phrase substitutions **rewrote the rulebook itself** — the
prohibition "«без умножений»" became "«сеть без умножений (сеть, не формат)»", so the rule
no longer forbade anything. Restored verbatim from a backup taken before the pass.

**Back up before a sweeping regex, and re-read the file that defines the rules.** A
find-and-replace does not know which occurrences are the disease and which are the
diagnosis.


## Wired as a pre-publish gate — 2026-08-10

<!-- claim-guard: ignore-section — the worked examples below quote forbidden strings -->

`scripts/pre_publish_hook.py` is registered in `~/.claude/settings.json` as a
**PreToolUse hook on `Bash`**. It engages only on `git commit` / `git push`, scans the
**added lines of the staged diff**, and blocks (exit 2) on BLOCK-level hits.

Four properties make it safe to leave on, and each one is a decision:

- **Staged diff only.** Pre-existing text in untouched files can never block a commit.
- **BLOCK only.** Warnings never stop anything.
- **Silent-allow on failure.** Missing git, odd repo, script exception -> the commit
  proceeds. A guard that bricks the toolchain gets deleted, and then it guards nothing.
- **Explicit suppression**, the same markers the scanner uses.

Verified end to end against a real repository:

| Phrasing | Result |
|---|---|
| "six patches submitted upstream to openXC7, none merged yet" | allowed |
| "tape-out path confirmed; the design is not fabricated" | allowed |
| "phi-paper has no arXiv ID as of today" | allowed |
| "an 83-format numeric catalog" | allowed |
| "TNF beats tapered formats by 2.4-6.4x" | allowed |
| "our patches были смержены в openXC7" | **blocked** |
| "our fabricated chip in silicon" | **blocked** |
| "the phi-paper is arXiv:2606.05017v3" | **blocked** |  <!-- claim-guard: ignore-line -->
| "TNF is best-in-class" | **blocked** |

## The four firewalls it now enforces beyond the format

<!-- claim-guard: ignore-section — this section quotes the strings it forbids -->

Previously these lived only as prose in four different skills, which is exactly why the
2026-08-09 overclaim got published.

| Rule | Counter-fact |
|---|---|
| openXC7 PR states move fast — verify, never recall | **all six merged** as of 2026-08-10T00:08Z (#109/#110/#115 on 08-09, #111/#112/#113 on 08-10). This row read "6 open, 0 merged" on 08-09 and "3 merged, 3 open" on 08-10. **Re-verify every time.** |
| never attach an arXiv ID to phi-paper | it has none; `au:"Vasilev"` alone returns 2607.09485, a different person |
| never call the design a fabricated chip | tape-out *path* confirmed is not silicon in hand |
| "84 formats" is historical | arXiv:2606.09686v2 v2 carries **83**; 84 is v1 only |

### `unless` clauses, because a denial is not a claim

"none merged yet" matched the merge rule and was blocked — the honest sentence punished
while the dishonest one passed elsewhere. Rules now take an optional fifth element, a regex
that suppresses the rule when the line **denies** the claim (`not merged`, `still open`,
`не смерж`, `awaiting merge`, …).

**A guard that blocks the correct phrasing teaches people to disable it.** The self-test
therefore pairs every forbidden phrase with its honest twin, and both must behave.

### One bug worth recording

The edit that added these rules was itself written by a script whose Python string was not
raw, so `\n` inside a regex became a literal newline and the module stopped parsing. Caught
by `ast.parse` before anything ran. **Use raw strings when generating code that contains
regexes** — and parse the result before trusting it.


## The rule that had to be retired — 2026-08-10

The merge firewall was written on 2026-08-09, when the state was 6 open / 0 merged. **All six
merged within thirty hours** — #109 20:56, #110 21:36, #115 21:43 on 09 Aug; #112 00:04,
#113 00:06, #111 00:08 on 10 Aug. Only issue **#114** (IDDR captures nothing on silicon)
remains open, and it is a report rather than a patch.

The rule then began **blocking the truth**, three separate times in one week, each time
rejecting the corrected text for being correct.

**A guard that hardcodes a fact becomes a liar when the fact moves.** The rule is now a WARN
that asserts nothing and asks for the live check:

```bash
gh api "repos/openXC7/nextpnr-xilinx/pulls?state=all&per_page=30" \
  --jq '.[]|select(.user.login=="gHashTag")|"#\(.number) merged=\(.merged_at)"'
```

The four other firewalls are safe because each rests on a **counter-fact that cannot move**
by itself: int8's 3% lead, the 32-LUT equality, "a design is not a fabricated chip", "83 not
84". The merge state was the only one that was a *snapshot*. Encode invariants, not
snapshots — and when a rule is a snapshot, say so where it is written.

## Still stale outside these files

<!-- claim-guard: ignore-section — this section quotes the strings it forbids -->

Live surfaces not covered by this run, all still on the old name and claim:

- **LinkedIn headline** — "Creator of GF-T ternary float format"
- **hh.ru resume** — per `~/job-search/README.md`
- **X bio** `@t27_dev` — "creator of GF-T ternary float"
- Habr articles already published — leave them; a published article is a record, and
  editing claims retroactively is worse than a follow-up note.

## The failure mode this guard had itself — 2026-08-10

<!-- claim-guard: ignore-section — quotes the strings it forbids, in order to explain them -->

It blocked **33 lines across 13 of 37 skills**, and all but one were correct text. A gate
that fires on a third of the library is not a gate: nobody can be running it, because
running it would have made this obvious on day one.

Two rules matched **proximity instead of assertion**:

| Rule | Matched | So it blocked |
|---|---|---|
| phi-paper / arXiv | `arXiv` within 30 chars of `phi-paper` | *"phi-paper — NO arXiv ID as of 2026-07-28 (verified)"*, *"for phi-paper that hour has not arrived"*, and a calendar entry whose whole job is checking the gate |
| fabricated silicon | `fabricated` near `chip`/`silicon` | *"**NOT** fabricated silicon"*, *"design ≠ fabricated"*, *"Tape-out path confirmed **is not** a chip in hand"* |

**Both were blocking exactly the sentences they exist to produce.** The openXC7 rule had
carried an `unless` clause since it was written and never had this problem; the other two
were written without one.

Fixes, in preference order — tighten the pattern first, add exemptions second:

1. Require a real arXiv number, or a verb of possession (*"is on arXiv"*, *"published on
   arXiv"*). Dropped `arXiv ID is` after it caught *"**missing** arXiv ID is"* and
   *"**until** the arXiv ID is live"* — a near-miss that would have re-introduced the same
   defect in a smaller form.
2. `unless` clauses for denials and conditionals: `not`, `≠`, `missing`, `until`, `once`,
   `as soon as`, `pending`.
3. Five `ignore-section` markers in this file, where the rulebook quotes its own forbidden
   strings.
4. One reworded description — *"never say best-in-class"* → *"never claim the top rank on
   any leaderboard"*. **The rule was right; the sentence was avoidable.** Prefer this over
   loosening a rule.

**33 → 1.** Each fix was tested in both directions before the next: a real violation must
still block, and the corrected wording must pass.

**The transferable rule: a guard that cries on correct text trains the reader to skip it,
and is worse than no guard** — because its silence then reads as approval.

## The rule that rotted three times in one week — and what replaced it

<!-- claim-guard: ignore-section — quotes the wordings it records as wrong -->

| When | The rule said | Reality |
|---|---|---|
| 2026-08-09 | "all six openXC7 PRs are OPEN, 0 merged" | three merged that evening |
| 2026-08-10 morning | "3 merged (#109 #110 #115) · 3 open" | correct for about ten hours |
| 2026-08-10 00:08Z | — | `hansfbaier` merged #111, #112 and #113 too |

Each version blocked the *corrected* text for being accurate, and each fix lasted less than
a day. **The defect was never the wording. It was that a state which changes daily was
written as a literal inside a checker.**

The rule is gone. Both directions now derive from `_state/upstream-state.json`:

- `understate()` — flags a formulaic denial (`OPEN, not merged`, `0 merged`, `none merged`)
  on a record whose PR the snapshot says is merged. This is what would have caught
  `resources.ts` claiming all six were open while three had landed.
- The snapshot is refreshed by `_state/live-state-check.py`, which also reports which files
  mention a PR that just moved.

So the guard now updates itself, and the self-test cases moved with it — a denial on
`/pull/111` blocks, the same line saying `MERGED` passes, and an unknown `#99999` is left
alone rather than guessed at.

**The transferable rule: if a fact needs re-checking, a checker must read it, not store
it.** A literal in a guard has all the rot of a literal in a draft and none of the review —
nobody re-reads the thing that is supposed to do the re-reading.

**Not parsed from prose.** `understate()` matches only formulaic note strings within an
eight-line window, because binding state words to PR numbers by proximity was tried in
`_state/live-state-check.py` and degraded on real data every time it was tuned.

## The one that survived, and should be answered rather than suppressed

<!-- claim-guard: ignore-section — quotes the flagged sentence verbatim -->

`numeric-conformance-toolkit/SKILL.md:95` says the catalog *"is validated to fabricated
silicon with an exhaustive-sweep + formal + post-silicon + mutation-kill dossier"*, offered
as a credibility anchor for outreach.

That is a genuine collision with this firewall, which holds that **no fabricated chip
exists**. Either Corona really was fabricated — in which case the firewall's wording needs
narrowing and the evidence recording — or the sentence overstates and must be softened
before it reaches a CV or a cover letter. **Not edited here: it is a substantive claim about
what exists, and that is the user's to settle, not a checker's.**

## The live surfaces — swept 2026-08-10, and this is where it must be run

<!-- claim-guard: ignore-section — quotes live copy in order to record it -->

This guard's own description says it protects *"a CV, a cover letter, a public profile"*. It
had only ever been run over `~/skills` and `_state/drafts`. Swept properly for the first
time:

| Surface | Result |
|---|---|
| **LinkedIn** — headline, About, 2-day-old post | **2 blocking, 5 warnings** — `GF-T`, `best-in-class`, `≈3–5.5×`, `Silicon confirmed` |
| **YouTube `@vibee_dev`** — channel description | **1 blocking** — *"готовый код на 42 языках"* |
| **dev.to** — top post title (26 Jan 2026) | **1 blocking** — *"Universal FPGA Compiler … 42 Programming Languages"* |
| GitHub profile bio — `φ² + 1/φ² = 3` | clean |
| `t27.ai` — `posts.ts`, `resources.ts`, README | clean |
| docs site — CSS and 20 root `.md` sampled | clean |

**Four blocking findings, all on channels, none on the site.** The owned surface has been
disciplined; the rented ones have not — which is the reverse of the risk, since the channels
are where recruiters and maintainers actually read.

**Run it here, not only on files.** The texts cannot be fetched without an authenticated
browser session, so this is a checklist step rather than a cron job:

1. LinkedIn About + headline + the most recent post
2. YouTube channel description
3. dev.to profile and top post titles
4. X bio *(not yet swept — no session was opened)*
5. `t27.ai` pages and README — these can be automated, and are already clean

Replacement copy for the LinkedIn items is drafted in
`_state/drafts/2026-08-10-live-surface-headlines.md`.

## Every rule audited against the source — 2026-08-10

<!-- claim-guard: ignore-section — the audit table names every forbidden phrase -->

After A20 found one rule enforcing a name absent from the codebase, all of them were checked
the same way: grep the `t27` repo for what each rule forbids and for what it recommends.

| Rule | Forbidden phrase in repo | Verdict |
|---|---|---|
| `best-in-class` | **0 files** | sound — the phrase lives only on LinkedIn and (until today) `AboutAuthor.tsx` |
| `0 multipliers` / `no multipl*` | 1 file — a *test name*, `rtl_count_mul_ops_empty (empty string → 0 multipliers)` | sound, and correctly tuned: it passes **`multiplier-free`**, which the repo uses in **45 files**, and passes `0 DSP48` |
| `best for FPGA` | **0 files** | sound but idle — it guards a claim nobody makes |
| `42 languages` | **0 files** | sound — the phrase is on channels, not in code |
| `84 formats` (WARN) | **2 files** — `ERRATA_2026-06-14.md` and a weakness audit, both *documenting* the correction to 83 | sound; those two are historical by design |
| ~~stale name → TNF~~ | **GF-T in 45 files, TNF in 0** | **wrong — disabled.** See A20 |
| `fabricated silicon` | — | **open**: `numeric-conformance-toolkit` claims validation *to fabricated silicon*, and whether a die exists is unsettled |

**Six of seven sound, one fatal, and the fatal one was the only rule about identity rather
than measurement.** The measurement rules were all derived from something checkable — a
benchmark, a vote count, an arXiv version — and survived. The name rule was derived from a
decision recorded in this library and never propagated to, or agreed by, the code.

**The distinction worth keeping:** a rule about *what is true* can be re-derived from the
artefact at any time. A rule about *what something is called* has no such anchor unless the
name is in the artefact. **Identity rules need a source-of-truth citation; measurement rules
carry their own.**

Also fixed: the multiplier rule's guidance text still said *"do not attribute it to TNF"*,
carrying the dead name into its own remedy.

## Check the built artefact, not the source — 2026-08-10

<!-- claim-guard: ignore-section — quotes the strings it removed -->

`AboutAuthor.tsx` was edited to remove *"benchmarks best-in-class (≈3–5.5×)"*. `grep` over
`src/` then returned **zero occurrences**, and that was reported as fixed.

**The claim still shipped.** It was found by grepping the built bundle, where it was still
present — because the rendered copy comes from `messages/en.json` and `messages/ru.json`, and
the component only reads them. The edit removed a string the page never displayed.

Sweeping the catalogues properly found **six** blocked claims in the two live locales, none
in any component, plus a seventh in `src/components/TechTree/techTreeData.ts`:

| | |
|---|---|
| `benchmarks best-in-class (≈3–5.5×)` | → the measured `2.4–6.4×` against tapered formats |
| `Ternary = no multiply ops` · `Троичное = без умножений` | → **the network** removes the multiply, which the rule always said |
| `"metrics": "42 languages"` (×2) · `"title": "No Multiplications"` | → reworded |
| `metrics: '42 languages'` in `techTreeData.ts` | → reworded |

`de`, `es` and `zh` were clean. All five locales now pass, all five parse, and the bundle
carries none of the blocked strings.

**The rule: for anything that ships, the artefact is the subject and the source is a
hypothesis about it.** Between them sit i18n catalogues, generated data, build-time
substitution and dead code — every one of which breaks the assumption that editing a
component changes what a reader sees.

```bash
npm run build:ci
for f in dist/assets/*.js; do python3 claim-guard/scripts/claim_guard.py "$f"; done
```

**And run it over `messages/*.json` directly** — that is where the copy actually lives, and
it is a text file the guard reads without any build at all.

## Swept beyond the website — 2026-08-10, and it is clean

The artefact lesson said the reach was too narrow. Widened:

| Surface | Result |
|---|---|
| `apps/queen`, `apps/queen-web`, `src/i18n` | **0 blocking** (40 files) |
| `trinity/docs`, `t27/docs` roots | **0** (50 files) |
| Public READMEs — `t27`, `trinity`, `trinity-fpga`, `tri-net`, `zig-golden-float`, `claim-audit-lab` | **0** |
| `apps/website/messages/*.json` × 5 | 0 — after today's six fixes |
| `t27.ai`, served bundle, fetched from the domain | **0** |

**A clean sweep is a result, and it is worth stating as one.** The website's message
catalogue was the only place carrying blocked copy, and it carried six. Everything else — two
other applications, two documentation trees, six public READMEs — was already right.

**That reframes what the guard is for.** It is not defending a corpus that drifts everywhere;
it is defending the **one surface where marketing copy lives**. Landing pages and i18n
catalogues attract superlatives because that is what they are written for. Specs, READMEs and
docs do not, because their authors are describing rather than persuading.

**So the check that matters most is the narrowest:** before any release, run it over
`messages/*.json` and the served bundle. The rest of the tree has earned less frequent
attention — measured, not assumed.

## Companion skills

- `social-command-deck` — the surfaces that still need the fix
- `content-plan-engine` — the copy this guard runs against before publishing
- `anomaly-register` — where the public-facing discrepancies are tracked

## The guard called a document clean that contained the claim it exists to catch

Measured 2026-08-24. `~/job-search/cv/cv_en.html` was dated 9 August — one day
after the 323 MHz figure was withdrawn — and carried it for thirteen more days
as a headline achievement, alongside "Silicon confirmed". `claim_guard.py`
scanned it and reported **clean**.

The self-test passed the whole time. That is the point: **a self-test built from
the rule table exercises the rules that exist and cannot notice one that is
missing.** Its green measures the rules, not the corpus.

### The control that finds this class

Feed the guard a document you already know is bad, from before it was fixed.
Not a synthetic string — the real stale file. If the guard reports clean, its
green means nothing and every earlier clean run must be discarded with it.

Four such controls now live in the self-test, taken from that CV rather than
from the rule table.

### Where the same claim was still live

The audit that followed, with the two missing rules added:

| surface | what it said | verdict |
|---|---|---|
| `gHashTag/gHashTag` README, 2 lines | `323 MHz · 41.2 GOPS` on the GF16 4×4 matmul | the withdrawn claim, exactly |
| `t27.ai` meta tags | `GFTernary decoder 66 LUT at 974.66 MHz` | different block; not withdrawn, but the deck says frequencies are not claimed at all |
| `arXiv:2606.05017` abstract | `GF16 codec ... at 323 MHz` | different block, same number; a published abstract, so his call and a version bump |

**A withdrawal is not done when the site is edited.** It is done when every
surface that repeats the figure has been swept — and the sweep needs a detector
whose own blind spots have been measured.

### The sweep, re-run 2026-09-05 — and what eleven days had not closed

Re-measured against the live surfaces, not against this table:

| surface | state on 2026-09-05 | |
|---|---|---|
| `gHashTag/gHashTag` README | **closed** — reads "earlier 323 MHz / 41.2 GOPS figures withdrawn after review", and no-die is stated on both shuttle rows | |
| `arXiv:2606.05017` | **still open at v4.** The v4 replacement queued 4 Sep was the erratum pass *about false hardware claims* and it fixed "fabricated dies" — while leaving `at 323 MHz` standing in the same abstract paragraph. Corrected in the v5 source | |
| `t27.ai` | **worse than recorded.** Not only the meta tags: the badge over the whole frontier section read `MEASURED ON SILICON` / `ИЗМЕРЕНО НА КРЕМНИИ`, the FAQ said "the die is at the fab", and the hero's second metric *was* the withdrawn MHz/LUT ranking, tagged `measured`. Corrected in `trinity` 248602af8 | |

Three lessons, none of them about the rule table.

**An erratum pass fixes the sentence it was told about.** v4 existed to remove a
false hardware claim, was checked against the one phrase a reviewer had named,
and shipped with a second withdrawn claim untouched eight words away. Check the
whole paragraph, not the diff you intended.

**A stale audit table reads as a closed one.** Two of the three rows above had
moved — one closed, one grown worse — and nothing in the table said when it was
measured. A finding without a re-measurement date is a claim like any other.

**The site contradicted itself in one file.** `MEASURED ON SILICON` sat 1100
lines above `stage: measured on FPGA, no silicon yet`. Grep for the honest
sentence too: where a corpus states a limit correctly somewhere, the places that
overstate it are findable by contradiction, without any rule knowing the number.

### And the rule that cried wolf

The first cut of the frequency rule flagged the deck's own boundary paragraph —
"Frequencies here are nextpnr unconstrained critical-path estimates, the logs
read PASS at 12.00 MHz" — because the negative lookahead was anchored at the
digits and could not see the disclaimer standing in front of them. Rules apply
per line; the negation belongs on the line. **A guard that flags the correction
as loudly as the error teaches its reader to skip it.**
