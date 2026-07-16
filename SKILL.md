---
name: blind-spots
description: >
  Finds the assumptions your ad budget is already riding on — and the cheapest test
  to settle each one. Point it at a brand (site + a few live ads, reviews optional)
  and it surfaces the unchecked bets behind the spend, scores each on how much is
  riding on it vs how well it's actually known, plots them on the Bet Matrix, and
  calls the #1 blind spot: high spend, no evidence. Every blind spot ships with the
  cheapest test that settles it and a decision rule committed before you look.
  Trigger on "run blind spots", "find my blind spots", "what am I assuming",
  "what don't we know about our brand", "audit my assumptions", "what should we
  test next", "bet matrix".
allowed-tools: Bash(python3 *) Read Write
---

# Blind Spots

**The problem this solves:** every dollar of ad spend rides on beliefs nobody ever checked. That the buyer is the 35-year-old mom in the brief. That people buy for the ingredient, not the convenience. That the discount is what closes them. That the hero SKU deserves the budget. Those beliefs got made once — in a kickoff deck, by a founder's hunch, by whoever wrote the first ad — and then the account scaled on top of them and nobody went back. They stopped being decisions and turned into furniture.

The expensive ones aren't the beliefs that are wrong. They're the beliefs that are **big and unexamined at the same time** — where the spend is heavy and the evidence is zero. That's a blind spot. You can run a whole account on one for a year and read the bad ROAS as a creative problem.

This skill treats a brand's marketing as what it actually is: **a portfolio of bets.** It reads what the brand claims, what its ads argue, and what its customers say, then works backwards to the bets underneath. Each bet gets scored on two axes and plotted:

- **Exposure** — how much of the spend and strategy rides on this being true.
- **Evidence** — how well it's actually known, versus assumed.

Four quadrants fall out:

| | Low evidence | High evidence |
|---|---|---|
| **High exposure** | 🔴 **Blind Spot** — you're paying for this to be true | 🟢 **Solid Ground** — big bet, and you know it |
| **Low exposure** | ⚪️ **Fog** — unknown, but cheap to be wrong about | 🔵 **Idle Edge** — you know it and you're *not* betting on it |

The red quadrant is the product. The blue one is the bonus: things the brand has proven and never put money behind.

Every blind spot ships with **the cheapest test that settles it** and a **decision rule** — what you'll do with each outcome, committed *before* the data lands, so the result can't be explained away after the fact.

The one script only renders the dashboard. **The reasoning is model judgment**, grounded in what the brand's own material actually says — quoted, every time. No API keys, no ad-platform login, no pip installs; the renderer is Python 3 standard library only. Output goes to `./blind-spots-run/` in the current folder.

**Portability:** `${CLAUDE_SKILL_DIR}` means this skill's own folder — if that variable isn't set in your environment (e.g. claude.ai), use the path to the folder containing this SKILL.md. If you can't open a browser at the end, run the renderer with `--no-open` and hand the user `dashboard.html`. If the session has no web access to read the brand's site, say so and work only from what the user pasted — never invent evidence you didn't read.

## 0 — Intake: the brand and what it's spending against

You need enough material to infer the bets. Ask for what's available; none of it requires a connector:

- **The brand's site URL** (required) — the homepage and the main product page.
- **2–5 live ads** (strongly preferred) — pasted copy: headline, primary text, CTA, offer, one line on the visual. The ads are where the bets are loudest.
- **Reviews** (optional) — a CSV export or pasted reviews. This is the single best evidence source; with it, evidence scores get real instead of inferred.
- **A competitor URL** (optional) — sharpens the Audience and Angle reads.

Then three context questions. Don't skip them; they set Exposure:

1. **What's the product, and who do you think you're selling to?** (1–2 sentences — this is the stated belief, and half the job is testing it.)
2. **Roughly what are you spending a month?** (A band is fine — under $10k / $10–50k / $50k+. Exposure is meaningless without it; a wrong bet at $80k/mo is a different animal than at $3k/mo.)
3. **What's the one thing you'd bet your account on being true?** (Their answer is almost always a candidate blind spot — it's the belief most load-bearing and least examined.)

Save the intake to `./blind-spots-run/intake.json`.

## 1 — Read the evidence (with your web tools)

Most DTC sites are JS-rendered, so a raw HTTP GET returns an empty shell. **Use a render-capable web tool** — if a JS-rendering scraper (Firecrawl or similar MCP) is connected, prefer it; a built-in web fetch that executes the page works too.

Capture to `./blind-spots-run/evidence/` (source URL on line 1 of each file):
- **Site** — the hero promise, who the copy speaks to, the lead product, price, the offer, the proof shown.
- **Ads** — for each: who it's addressed to, the reason-to-buy it leads with, the offer, the product pushed, the placement it's built for.
- **Reviews** (if given) — who reviewers say they are, what they say they bought it *for*, the words they use, what they compare it to.
- **Competitor** (if given) — who they target and what they lead with.

Read for **divergence**. The bets live in the gaps: where the site says one buyer and the reviews say another; where the ads lead on an angle the reviews never mention; where the brand's stated target and the language of its actual customers don't match.

## 2 — Surface the bets (this is your job, not a script's)

Work backwards from the spend to the belief underneath. For each of the **five bet types**, name what this brand is implicitly betting:

| Bet type | The question it answers | What a bet looks like |
|---|---|---|
| **Audience** | Who do we pay to reach? | "Our buyer is the 35-year-old wellness mom." |
| **Angle** | What reason-to-buy do we lead with? | "People buy us for the clean ingredients." |
| **Offer** | What makes them say yes? | "The 20% first-order discount is what closes it." |
| **Product** | Which SKU gets the budget? | "The starter kit should lead all cold traffic." |
| **Channel** | Where do we buy attention? | "Meta feed is where this product gets discovered." |

Rules on form:

- **State each bet as a belief the brand is acting on, in plain English** — the way a founder would say it out loud, not as a research topic. "Our buyer is the wellness mom," not "audience segmentation warrants investigation."
- **One bet per line. No stacking, no either/or.** If a bet contains "and," it's two bets.
- **Quote the evidence.** For every bet, pull the actual line from the site, the ad, or a review that shows the brand acting on it. A bet you can't source is you guessing — drop it.
- **Name what's missing as plainly as what's there.** "No review in the export mentions ingredients" is evidence. Absence is the most under-read signal in the pile.
- **The kill rule: if answering it changes nothing you'd do, it's trivia.** A model handed a pile of research reaches for tidy factual gaps — a stale press page, a copy inconsistency — because they're easy to name. Those aren't blind spots. A blind spot touches who you sell to, why they buy, what you charge, what you push, or where you buy attention. **Five real bets beat twenty filler ones.** If the evidence only supports three, write three.
- **Never invent a bet to fill a category.** If the brand genuinely has one product and one channel, say the category is clean and move on.

## 3 — Score and plot

Score each bet on two independent 0–10 axes. **Score them separately** — the whole method breaks if you let one leak into the other.

**Exposure (0–10) — how much rides on this being right?**
- 8–10: every ad depends on it; if it's wrong, the account strategy is wrong.
- 5–7: a meaningful share of spend leans on it.
- 0–4: a small or reversible slice.
- Weight by the spend band from intake. The same bet is a 9 at $80k/mo and a 4 at $3k/mo.

**Evidence (0–10) — how well is it actually known?**
- 8–10: proven by data the brand has — reviews, tests, account results — not by belief.
- 5–7: real supporting signal, but partial or indirect.
- 0–4: asserted. Everyone repeats it; nobody's checked it.
- **A belief being repeated everywhere is not evidence.** The site saying it, the deck saying it, and the ads saying it is one source, not three. Score the *independent* evidence.

Quadrant follows mechanically — high is ≥6, low is ≤5:

- exposure high + evidence low → **blind_spot**
- exposure high + evidence high → **solid_ground**
- exposure low + evidence low → **fog**
- exposure low + evidence high → **idle_edge**

**Calibration — where this goes wrong:**
- **Don't flatter the brand.** The instinct is to score evidence high because the brand states the belief confidently. Confidence isn't evidence. If nobody checked, it's a 2 — say so.
- **Don't manufacture drama either.** A brand with real review data behind its angle has Solid Ground; call it and move on. Inflating everything into a blind spot makes the red quadrant meaningless.
- **The Idle Edge is worth real attention.** A brand that's proven something and spends nothing against it is leaving money on the table — that's a finding, not a footnote.

## 4 — The #1 blind spot: the test and the decision rule

Pick the single highest-exposure, lowest-evidence bet. That one gets the full treatment:

- **The bet** — the belief, stated plainly.
- **The assumption** — what has to be true for the spend to make sense.
- **What's missing** — the evidence that would exist if anyone had checked, and doesn't.
- **The cheapest test that settles it** — specific and small. The bar is what a brand could run *this week*: a split test on the angle, a $300 ad set against the un-targeted audience, ten customer replies, a landing page with the other promise. Not a research project. If your test costs more than the bet, you've written a worse bet.
- **The decision rule** — **the most important field.** What happens with each outcome, committed before the data lands: *"If the un-targeted audience beats the current one on CPA over 5 days, we move 30% of budget there. If it doesn't, we stop asking and the audience bet is settled."* A test without a pre-committed rule gets rationalized after the fact — that's how a brand runs the test and changes nothing.

Write the decision rule so **both branches actually do something** — including "we stop asking." Settling a question *is* a result.

## 5 — Write `./blind-spots-run/findings.json`

In EXACTLY this schema:

```json
{
  "brand": "Brand Name",
  "generated_on": "YYYY-MM-DD",
  "product_context": "what's sold + who they think they sell to, echoed back",
  "spend_band": "under $10k/mo | $10-50k/mo | $50k+/mo",
  "bets": [{
    "id": "bet-1",
    "type": "Audience|Angle|Offer|Product|Channel",
    "bet": "the belief, in plain English, as the brand would say it",
    "evidence_for": "the actual line from the site/ad/review that shows them acting on it, quoted",
    "evidence_against": "what's missing or what contradicts it — quoted or plainly named",
    "exposure": 0,
    "evidence": 0,
    "quadrant": "blind_spot|solid_ground|fog|idle_edge",
    "why": "one or two sentences grounding both scores",
    "what_it_costs": "what happens to the account if this bet is wrong"
  }],
  "top_blind_spot": {
    "bet_id": "bet-1",
    "the_bet": "",
    "the_assumption": "",
    "whats_missing": "",
    "cheapest_test": "",
    "test_cost": "e.g. $300 and 5 days",
    "decision_rule": "If X → we do Y. If not → we do Z."
  },
  "idle_edges": ["one line per proven-but-unbacked thing worth spending against"],
  "caveats": ["honest limits of this run"]
}
```

- Every bet carries `evidence_for` **and** `evidence_against`. If `evidence_for` is empty, the bet is an assertion — that's the point, say it.
- `top_blind_spot` is required whenever any bet lands in the red quadrant. If none do, say so plainly and skip the key — a brand with no blind spots is a real (rare) result, not a failure of the run.
- `caveats` is mandatory. Always include: *"This reads the evidence it was given — the site, the ads, and whatever reviews were provided. It can't see your account data, your margins, or your customers' actual behavior, so Exposure is an estimate and Evidence is a floor, not a ceiling. It surfaces the test; it doesn't run it."* Plus run-specific limits (no reviews provided, site half-rendered, one ad only, etc.).

## 6 — Render the dashboard

```
python3 ${CLAUDE_SKILL_DIR}/scripts/render_report.py
```

Reads `findings.json`, writes `./blind-spots-run/dashboard.html` (dark mode: the **Bet Matrix** as a 2×2 scatter with every bet plotted and the blind-spot quadrant lit red, a card per bet with its two scores and both sides of the evidence, the #1 blind spot broken out with its test and decision rule in a "commit to this" block, and the idle edges), and opens it.

## 7 — Report in chat

Close with: the count by quadrant (X blind spots / Y solid / Z fog / W idle edges); **the #1 blind spot stated as the belief itself** — *"you're spending $Xk a month on the assumption that _____, and nothing in your reviews says it's true"*; the cheapest test and its decision rule; and the one-liner — *"none of these are wrong. They're just unchecked, and you're paying for them to be right."*

---

## Notes
- **Zero API keys, no ad-platform login.** The site is fetched with your built-in web tools, the ads are pasted, the renderer is stdlib Python.
- **The judgment is the product.** The script only draws the matrix. Which bets exist, what the evidence really says, and the two scores are model reasoning — never outsource them to a keyword match.
- **Quote the brand to itself.** Every bet shows the line that proves they're acting on it. Without the quote there's nothing to argue with, and the whole thing reads as an opinion.
- **This is not an audit and shouldn't pretend to be.** It doesn't grade the ads or the funnel — it names what's unexamined underneath them. Be honest in the report: Exposure is estimated from a spend band, not measured, and a low Evidence score means *nobody checked*, not *it's false*. The blind spot isn't an accusation, it's an unread instrument.
- **Tone:** a strategist who respects the account. The brand isn't dumb for having bets — every brand runs on them. The job is showing which ones are big enough to be worth an afternoon and $300 to settle.
