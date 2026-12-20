# How to explain our contribution to the professor

Keep it simple and honest. The contribution is **not a new method**. We **applied existing checks to clinical agents for the first time, measured how often reports pass them, and compared agents across papers on the same problem.** Slides 6 and 7 already make this case.

---

## The contribution in one sentence

> "Earlier work proposed the ideas separately; we are the first to apply the timing check and the shared-error check to a defined set of clinical-agent papers, count how often reports pass them, and compare agents that tackle the same clinical problem."

---

## The four contributions

Present each one as "what existed → what we added → what we found."

| # | What existed before | What we added | What it showed |
|---|---|---|---|
| **1. Decision-time audit (RQ1)** | El Arab and Ren argued that agents should be tested interactively, with information arriving over time | Four nested checks applied to **all 63 reports** in the window | Only **4 of 50** scored the action while information was still arriving |
| **2. Shared-error audit (RQ2)** | Chow and Li, and Amoei, measured overlapping errors in single studies | A recoverability classification (**exact, range or not recoverable**) applied across **58 comparisons** | Only **7 of 58** let a reader count shared errors |
| **3. Cross-paper benchmark (RQ3)** | Reviews listed agents but didn't compare them, because test sets differ | Agents grouped by **clinical problem** and compared by **gain over their own comparator**, with the strength of each evaluation recorded alongside (31 reports, 9 problems) | The largest gains came where the agent had **knowledge its comparator lacked**; an added critic lowered the score |
| **4. Taxonomy with comparability dimensions (RQ4)** | Taxonomies described purpose, design and setting | **D10 to D13**: workflow attribution, backbone comparison, hosting and model settings | **13 of 34** can't separate workflow from model; **12 of 34** never named a host |

Then point to what follows from them:

- the **gap-and-fix table** (slide 28)
- the **proposed decision-time evaluation** (slide 29), a concrete design future studies can use

---

## What to say (about 45 seconds)

> "Our contribution is in three parts. First, two audits: we checked all 63 reports in the window for two things a clinician needs: what the agent knew when it acted, and whether a reader can tell which errors a second system would catch. The ideas came from earlier methods papers, but nobody had applied them to clinical agents. The answer is: rarely. 4 of 50, and 7 of 58.
>
> Second, the cross-paper benchmark you asked for. No two papers share a test set, so we compared gains over each paper's own comparator, grouped by clinical problem. That gave a clear pattern: big gains come from added knowledge, not extra agent steps.
>
> Third, we turned each gap into a concrete change in study design, and proposed a three-stage evaluation that answers both questions at once."

---

## Why this is a real contribution

- **Measuring something nobody had counted is a contribution.** "We know reports are weak" is an opinion. "4 of 50" is evidence.
- **The benchmark answers a question earlier reviews couldn't**: which approaches gain most on the same problem.
- **D10 to D13 make the taxonomy useful for comparison**, not just description.
- **The recommendations are actionable**: state the cutoff, score the action, publish the four counts, name the host.

---

## Questions he may ask

| He asks | You say |
|---|---|
| "So you didn't invent a method?" | "No. The novelty is applying these checks to clinical agents and measuring the result. Before this, nobody knew how often reports pass them." |
| "Isn't this obvious?" | "It may be suspected, but it wasn't measured. Now there are numbers future studies can be judged against." |
| "Why should anyone trust your counts?" | "Every count traces back to a quoted passage and page. A second check corrected 12 codes in 7 reports. Full second extraction and risk-of-bias are still pending, and we say so." |
| "What can someone *do* with this?" | "Use the three-stage evaluation on slide 29, and the seven fixes on slide 28." |

---

## Don't claim

- **That we invented the shared-error or timing methods.** Credit Chow and Li, Amoei, El Arab and Ren, as slide 6 does.
- **That we found the best agent.** The benchmark shows where gains come from, not a winner.
- **That the coding is fully verified.** One reviewer extracted, with a targeted second check. The rest is pending.
- **That the proposed evaluation is validated.** It hasn't been tested yet (slide 29 says so).

---

## Where it appears in the deck

- **Slide 6:** what earlier work had, next to what we add.
- **Slide 7:** the four research questions and the instrument for each.
- **Slide 32 speaker note:** "our novelty is applying recoverability and decision-time checks to a defined corpus and comparing agents on the same problem."
