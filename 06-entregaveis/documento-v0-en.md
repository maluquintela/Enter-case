> SUBSTITUÍDO pelo `documento-v1.md`. Atenção: as frases sobre o efeito pequeno da qualidade foram corrigidas na v1 (ver `05-hipoteses-riscos/correcao-efeito-qualidade-mm.md`).

# Shift Copilot: where retention is won or lost, and the one bet

> DRAFT v0. Items marked 🔶 are the author's decisions and are currently proposals. Numbers: `shift-copilot-case-data.xlsx` (extract 2026-05-31), recomputed; scripts in `03-dados/analises/`.

## 1. Diagnosis

**One-line reading.** Retention is a Mid-Market and SMB problem decided in the first three weeks of a seat's life, and what separates seats that stay from seats that leave is a recurring usage rhythm, not first value alone.

**Where the leak is.** Of 999 onboarded seats, 466 are active and 533 are lost. 82% of the losses are Mid-Market (216) and SMB (223). Enterprise loses 94 seats and keeps 73%: its question is expansion, not retention. In Mid-Market, 43% of lost seats leave in their first week, 69% within three weeks and 91% within eight; after week 8 the curve flattens (38% retained at week 8, about 30% at week 24).

**What moves the numbers: usage rhythm.** Mid-Market seats observed for at least eight weeks (n=310):

| Seats that… | Seats | Still active at week 8 |
|---|---|---|
| reached rhythm (more than 10 actions per week) | 87 | 91% |
| did not | 223 | 18% |

Among seats that never reached rhythm, first value by day 7 (FV@D7) makes no difference: 15% with it and 19% without it are still active. FV is a gateway, not a cause: 45% of seats with FV reach rhythm, against 14% without. Of the 216 lost Mid-Market seats, 203 never reached rhythm (121 without FV, 82 with it).

**What does not move them.** CSM coverage (37% of covered seats active vs 39% of uncovered). Breadth of features used, once rhythm is controlled. Persona (rhythm ranges 17% to 36%, on groups of 42 to 56 seats). Quality complaints matter modestly (43% vs 49% active at equal FV status). The most requested features (Salesforce write-back, bulk export) come from healthy accounts or are convenience asks.

**Symptom vs cause.** Low FV (50% of MM seats), at-risk logos (16 of 30) and quality complaints (40% of seats) are symptoms. The proximate cause is that seats never form a recurring pattern of use. Caveat: the data has no weekly series per seat, and average weekly actions is partly an outcome (seats that stay accumulate actions). I treat rhythm as a strong association and build the causal share into the model as an explicit assumption.

**Size of the pools.** 216 Mid-Market seats lost. Mid-Market holds R$65.0k of current MRR (33% of the company); 54% of it (R$35.1k) sits in 16 at-risk logos, 9 of which renew within 180 days (R$24.5k).

## 2. Where I will focus

**Why this problem.** I focus on Mid-Market seats in their first three weeks. (a) Volume that is still arriving: about 21.5 new Mid-Market seats a month, steady, against 4 to 9 for SMB, which fell from 35 in March 2025 to 4 in May 2026. (b) Money still to protect: R$65.0k of MRR vs R$30.2k in SMB. (c) Readable: about 64 seats in 90 days. (d) The same early-exit mechanism as SMB: 69% of losses within three weeks, 86% of lost seats never above six actions a week. (e) The largest FV sensitivity (active 47% with FV vs 30% without). SMB is more severe per seat (25% survival vs 38%), but new SMB logos fell from 44 to 23 to 5 per half-year, and I cannot tell whether that is a commercial choice or a result of poor retention (🔶 a question for the live session).

**The bet.** *A first routine that is born in the first session, comes back with the user's consent and spreads through the account.* For newly onboarded Mid-Market seats, in their first three weeks, the change in behavior is from one-off use to a weekly routine (more than 10 actions a week by the end of week 3). Seven parts, one rule: Copilot acts only when the user says yes.
1. First task guided by role instead of a blank canvas.
2. That task is chosen because the work repeats it (weekly summary, meeting prep).
3. One click to schedule it ("every Monday, 9am").
4. Return invitations on days 2 to 10 that propose a concrete action ("Want me to prepare your summary?"); the product runs only after one tap.
5. Event-based invitations, such as an upcoming meeting.
6. A weekly recap, delivered by the routine the user scheduled.
7. A team library, where one seat's routine becomes a one-click start for colleagues.

**What ships first.** 🔶 Three non-negotiables: (1) the first-session routine (parts 1 to 3); (2) time-based return invitations with consent (part 4); (3) the weekly recap as the output of the scheduled routine (part 6), which is cheap once routines exist. Deferred: event-based invitations (part 5), safe to postpone because time-based invitations cover the same window without a calendar or e-mail integration; the team library (part 7), safe because the routine works for a single seat and its evidence is weakest (association only). Also out of the first version: memory, Slack or extension integrations, and agent actions without the user's command.

**The impact math.** Outcome metric: *week-8 retention of newly onboarded Mid-Market seats*: the share of seats onboarded in the window that are still active (used the product in the last 21 days) 56 days after onboarding. Baseline 38.4% (seats observed at least 8 weeks, n=310; the cohort table gives 37.6%).
- New Mid-Market seats in 90 days: 64 (21.5 a month, last six months; assumption).
- Share of seats reaching rhythm by week 3: 28% today (proxy); +10 points in the base case (assumption).
- Retention at week 8: 91% with rhythm vs 18% without, so each point of rhythm adds 0.73 points of retention.
- Causal share: 50% (assumption: rhythm is partly an outcome).
- Base case: +10 × 0.73 × 50% = +3.6 points: 38.4% to 42.0%, or +2.3 seats per 90-day cohort.
- Company level: about 192 new seats in 90 days (Enterprise 100, Mid-Market 64, SMB 28), blended week-8 retention 57.3%; base case +1.2 points.
- Revenue: R$180 per seat a month, R$2,160 a year, times 0.84 persistence from week 8 to week 24 (30.5% / 36.3%, assumption), about R$1.8k per seat saved.

| Scenario | Rhythm uplift | Causal share | Week-8 retention (MM) | Seats per 90 days | Annual revenue | Blended retention |
|---|---|---|---|---|---|---|
| Conservative | +5 pts | 50% | +1.8 pts | +1.2 | R$2.1k | +0.6 pts |
| Base | +10 pts | 50% | +3.6 pts | +2.3 | R$4.2k | +1.2 pts |
| Upside | +15 pts | 100% | +10.9 pts | +7.0 | R$12.7k | +3.6 pts |

The absolute size is modest because Mid-Market receives about 64 seats a quarter; the effect repeats with every cohort. All inputs are editable in the model: inflow, baseline rhythm, uplift, causal share, persistence, price. 🔶 The uplift and causal share are proposals.

**Leading indicator.** Share of new Mid-Market seats reaching rhythm (more than 10 actions a week) by the end of week 3. Today: 29% (proxy from average weekly actions of seats observed at least three weeks, n=333; weekly instrumentation is needed). 🔶 Target: 39%. Secondary: invitation acceptance rate (no baseline, new). With about 15 seats per three weeks, the read is directional, not statistical.

**Counter-metrics.** 🔶 Thresholds are proposals.

| Guardrail | Today | Retreat if |
|---|---|---|
| FV@D7, Mid-Market | 50% | below 45% |
| Week-8 retention of seats already at rhythm | 91% | below 85% |
| Seats reporting a wrong or unreliable answer | 40% | above 45% |
| Invitation mute or opt-out rate | not measured (new) | set after the pilot baseline |

## 3. What I decided NOT to pursue

🔶 Proposals.

**SMB as the primary segment.** It is the worst per seat (25% survival; 17 of the 18 cancelled logos). I park it because the inflow is collapsing (35 seats a month in March 2025, 4 in May 2026), so a 2 to 3 week signal is unreadable (about 5 seats), and the cause of the decline is unknown. The routine mechanism carries over to SMB if the first cohorts work; I would revisit it once the live session clarifies whether SMB is being deprioritized on purpose.

**Answer quality and source citations.** It matters: 40% of Mid-Market seats reported a wrong answer, and 11 accounts ask for citations. I park it as a lever because its effect on rhythm is small (26% of seats reporting an issue reach rhythm vs 32%; 43% vs 49% active at equal FV), its loss skews later (29% of their losses fall in weeks 4 to 8 vs 17%), and the fix (retrieval and calibration) is too large for the first version. It stays a guardrail with a retreat threshold; a breach reopens it.

**Human coverage: more CSMs or an executive sponsor program.** Sponsored seats stay at 56% vs 36% in Mid-Market, but only 41 seats have one, and they start better (FV 61% vs 49%; 12.7 vs 7.0 actions a week), which points to selection. CSM-covered seats do not retain better (37% vs 39%). It does not scale at Mid-Market economics (CAC R$6k per logo). The bet productizes what a sponsor does (a recurring ritual and a visible owner) rather than hiring it.
