# Blind Spots 🔦

**Every dollar you spend rides on something nobody ever checked.**

Blind Spots treats your marketing as what it actually is — **a portfolio of bets**. It reads
what your brand claims, what your ads argue, and what your customers actually say, then works
backwards to the beliefs underneath the spend. Each bet gets scored on two axes and plotted on
the **Bet Matrix**:

- **Exposure** — how much of your spend and strategy rides on this being true
- **Evidence** — how well it's actually known, versus assumed

|  | Low evidence | High evidence |
|---|---|---|
| **High exposure** | 🔴 **Blind Spot** — you're paying for this to be true | 🟢 **Solid Ground** — big bet, and you know it |
| **Low exposure** | ⚪️ **Fog** — unknown, but cheap to be wrong about | 🔵 **Idle Edge** — you know it and you're *not* betting on it |

The red quadrant is the product. The blue one is the bonus: things you've already proven and
never put a dollar behind.

Your #1 blind spot ships with **the cheapest test that settles it** and a **decision rule** —
what you'll do with each outcome, committed *before* the data lands, so the result can't be
explained away afterward.

## Why this matters

The expensive beliefs aren't the ones that are wrong. They're the ones that are **big and
unexamined at the same time**. That the buyer is the 35-year-old mom in the brief. That people
buy for the ingredient, not the convenience. That the discount is what closes them. Those got
decided once — in a kickoff deck, by a founder's hunch, by whoever wrote the first ad — and
then the account scaled on top of them and nobody went back. They stopped being decisions and
became furniture.

You can run an account on a wrong one for a year and read the bad ROAS as a creative problem.

## The five bet types

| Bet | The question it answers |
|---|---|
| 👤 **Audience** | Who do we pay to reach? |
| 💬 **Angle** | What reason-to-buy do we lead with? |
| 🏷️ **Offer** | What makes them say yes? |
| 📦 **Product** | Which SKU gets the budget? |
| 📡 **Channel** | Where do we buy attention? |

## What you need

- Claude (Desktop, claude.ai, or Claude Code)
- Your brand's site URL
- 2–5 live ads, pasted into chat (this is where the bets are loudest)
- Optional but powerful: a reviews export — with it, evidence scores get real instead of inferred

**No API keys. No ad-platform login. No installs.** The site is fetched with Claude's web
tools; the renderer is Python 3 standard library only.

## Quick start

1. Install the skill:
   - **Claude Desktop / claude.ai:** Settings → Capabilities → Skills → upload the skill zip
   - **Claude Code:** clone this repo into your skills folder:
     ```
     git clone https://github.com/mikefutia/blind-spots.git ~/.claude/skills/blind-spots
     ```
2. Start a new chat and say: **"run blind spots"**
3. Give it your site + a few ads (or try `sample-run.md` for an instant demo).
4. Answer three questions — what you sell, roughly what you spend, and the one thing you'd bet
   your account on being true.
5. Get your Bet Matrix, your #1 blind spot, and the test that settles it.

## What it will not do

- **Run the test.** It tells you the cheapest way to settle the question and what to do with
  each outcome. Your account produces the answer.
- **See your data.** It reads what you give it. Exposure is estimated from a spend band, not
  measured, and a low Evidence score means *nobody checked* — not *it's false*.
- **Grade your ads or your funnel.** That's a different job. This names what's unexamined
  underneath them.

A blind spot isn't an accusation. It's an unread instrument.

---

## Credit

Built by **[Mike Futia](https://x.com/mikefutia)** and shared free as part of **[SCALE AI](https://www.skool.com/scale-ai/about)** — the community for DTC brands and creative agencies building real marketing systems with AI.

If this settled a question you'd been arguing about for a year, come say hi in SCALE AI.

## License

[MIT](LICENSE) © 2026 SCALE AI / Mike Futia
