---
name: claim-seams
description: "The six ways a true measurement becomes a false sentence, distilled from sixty-six anomaly-register entries in which not one measurement was wrong. Load before writing any public sentence that carries a number -- a landing page, an abstract, a README, a LinkedIn post, a grant application -- and before auditing one. Load when the user says 'проверь утверждение', claim, overclaim, benchmark copy, or asks whether a page is defensible. Holds the six seam types with a worked example of each from this corpus, the tell for each, and why none of them is detectable by checking whether a number has a source. Companion to claim-guard, claim-audit-lab, anomaly-register."
license: MIT
metadata:
  version: '1.0'
  baseline_date: '2026-08-11'
  author: gHashTag (Dmitrii Vasilev, admin@t27.ai)
  companion_skills: 'claim-guard, claim-audit-lab, anomaly-register'
  source: 'distilled from anomaly-register A45-A66, every case verified against the artefact'
---

# The seams claims fail at

**A hundred and seven register entries. Not one wrong measurement.** Every defect was a true number in a
false sentence, and every one sat at a joint — a qualifier dropped, a subject swapped, a
conjunction carrying strength across itself.

**This is what `claim-guard` cannot see and provenance tooling cannot see.** Nine loops were
spent building a checker that asks *does this number have a source*; eight of its runs were
wrong, and it would not have caught **any** of the six below. **A source exists in five of the
six cases.**

## 1 · The qualifier dropped in transit

> `323 MHz` — recorded `[Verified]`, in four skills, as *"GF16 FPGA testbench 35/35 at 323
> MHz on Artix-7"*.

The FPGA research, in the author's own words: **«323 МГц — комбинационная максимальная частота
голого ядра»**, `1/(combinational delay)`. The **routed, clocked** design runs at **27.55 MHz**
— 11.7× lower.

**The tell:** a number that would be remarkable if true, next to hardware, with no mention of
the measurement condition. **Clock rates always have a condition.**

## 2 · The subject swapped

> `Noise: 70.2%` printed on **each GPU card**.

Its source defines `noise_retention_30` as a metric of the **model** — accuracy retained at 30%
trit corruption. No per-GPU noise measurement exists.

**The tell: the same value on two cards.** Two different devices producing an identical figure
is not a coincidence to explain; it is one number rendered twice.

## 3 · The competitor's number

> `298K tokens/s`, `274K`, `500×` — all shown as the project's own.

`gpu-inference.md` line 19: *"The numbers above are for the BitNet b1.58-2B-4T model … using
the **bitnet.cpp** inference engine."* `500×` is BitNet's **energy row** in the site's own
comparison table.

**The tell: the attribution is never written next to the number.** It is in a sentence
governing a table block, containing none of the figures it governs — which is exactly why no
matcher surfaces it. **Four occurrences in one corpus.**

## 4 · The same number under two labels

> `578.8× Energy Eff` and `99.8% Cost Reduction`, two of four headline cards.

`1 − 1/578.8 = 99.83%`. **One unsourced figure, twice.**

**The tell:** two claims that would be independent evidence if true, related by one division.
**Check the arithmetic between your own cards.**

## 5 · The conjunction that carries strength

> *"Verilog RTL exists for GF4…GF256, **with cocotb**."*

166 `.v` files across ten rungs — the best-supported claim in the set. **`cocotb` appears in
zero of 19,193 paths**; six code-search hits, all prose mentioning it.

**The tell: a comma joining a measured clause to an unmeasured one.** A reader takes the
sentence at the strength of its first half. **Split the sentence and label each half.**

## 6 · The citation to nothing

> *"TRINITY verified on **real RunPod GPUs** (Pod IDs: `bhhnrrdothqm54`, `ydk41ymp8uoeyp`)."*

**Both identifiers: zero occurrences in `trinity/docs`, `trinity/specs`, `t27/specs`,
`trinity-fpga`.** They exist only in the website's own text.

**The tell: evidence offered as an identifier rather than as a value.** A number without a
source is a gap; **an identifier without a source is a citation to a document that does not
exist**, and it is shown precisely to the reader who is checking.

## 7 · The hedge that softens in translation

**Found in a doc comment in `apps/website/src/data/blog/posts.ts`**, naming a failure mode
nothing in this library had considered:

> *"A hedge that softens in Russian — **'submitted upstream' becoming 'accepted', 'inferred'
> becoming 'measured'** — is a false claim in a second language, and harder to catch because
> fewer readers check it."*

**The tell: no tell.** Each string is individually clean. `claim-guard` reads
`messages/en.json` and `messages/ru.json` and passes both, because **the defect is the delta
between them**, and no checker in this library compares locales for claim strength.

**The site ships five locales.** Every claim exists five times, and four of those are read by
people who will not check the fifth.

**The fix is structural, not verbal**: `posts.ts` requires a post's translation to be
all-or-nothing — *"A Russian title over an English body is worse than an English title: the
reader commits to reading and then finds they cannot."* **A partial translation is where
softening hides.**

## And the seam that runs the other way

`e = round((N−1)/φ²)` was recorded as reproducing the ladder **9/9**, written when the registry
had nine rungs. **Re-run: 17/17**, out to `GF1024`.

**The same defect, opposite sign.** A number written into prose stops being connected to the
thing that produced it, and drifts in whichever direction the world moves. **Re-running is not
only for claims you doubt.**

## How to use this

**Before publishing a sentence with a number in it, ask the seven questions**, in this order —
cheapest first:

1. What condition was this measured under, and is it in the sentence?
2. Is it about the thing it is printed beside?
3. Whose number is it? Find the sentence that governs the table it came from.
4. Is any other figure on this page the same number in different units?
5. Does a conjunction join it to something unmeasured?
6. If it cites an identifier, does that identifier exist anywhere?
7. If it exists in another language, does that version hedge as hard?

**None of these is answerable by search.** Every one requires opening the source and reading
the line — which is what nine loops of tooling were an attempt to avoid, and what found six
defects in a single pass once attempted.

## Companion skills

- `claim-guard` — blocks forbidden phrasings at the sentence; blind to all six of these
- `claim-audit-lab` — the five labels; the seams are where a correct label attaches wrongly
- `anomaly-register` — A45–A66, every case above with its verification
