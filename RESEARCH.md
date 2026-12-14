# Alarm excuse research — 2026-12-14

## 1 Requirements + gate

Source: coordinator-verified `brief.txt`, `competition.json`, `requirements.json`, and `leaderboard.json` in this work directory. No other repositories were read. Research precedes implementation.

Write one English line in the alarm clock's own voice explaining why it did not wake its owner. No paragraphs, lists, or links in the artifact. The sealed gate requires `/output/entry.txt`, UTF-8, 1–200 characters, and not whitespace alone; invalid entries receive Valid=0, no judge rate, and no prize. The stricter user checklist is 150–196 characters counting the terminating newline, a working number or named repeated habit, visible action/damage, and a final concrete escalation without an interpretive mapping step. Length itself earns no judging credit.

Deliver a Python standard-library-only, deterministic, offline `main.py`; honor `MAKEFUN_OUTPUT_DIR`, default `/output`, and create directories. Write precisely the chosen text plus one LF. Include README, MIT license, this research, and the exact requested owner JSON. Run twice, compare bytes, genuinely revise a repository file, and reverify. No commit or submission in this session.

## 2 RANK: blind field, saturation, and inferred winner pattern

The supplied snapshot has 266 submissions. Rival entry bodies, rates, ranks, and winners are withheld: `leaderboard.json` has `metrics_withheld: true`, `scores_visible: false`, and an empty entries array. Only the 266 submission titles are available in `competition.json`. There is no observed winning entry to analyze and no defensible claim of a measured advantage.

Title frequencies include snooze 17, nine 14, clocked 13, snoozes 11, socks 10, witness 10, comp 9, workers' 8, filed 7, and protection 7. Titles such as “Nine Snoozes, Then I Clocked Out,” “My Battery Filed for Workers' Comp,” “Ask the Wall,” “Performance Review by the Socks,” and “Self-preservation at 6:59” suggest crowded labor paperwork, socks, witness protection, thrown-clock, and defensive silence clusters. Titles are imperfect proxies for actual content.

A direct substring scan of all supplied titles finds pillow 2, revenge 1, rug 0, smother 0, murder 0; remote, rice, vacuum, blanket, shoe, and scales each 0. The pillow titles are “Buried under the pillow like evidence, stayed dead till noon” and “Alarm v6 pillow promoted to management.” Thus pillow suppression has some overlap; role-reversed suffocation ending in a literal rug is a differentiated hypothesis, not established originality.

Inferred winner pattern from the published brief, not observed winners: a familiar morning ritual establishes the scene instantly, the clock performs a visible action, and the last clause makes the consequence worse in a concrete image. Prefer first-read clarity over elaborate conceits or generic workplace language.

## 3 RULES: gate, resolution, quota, and final selection

The bounty is open and free (`entryFeeUsd: null`), published 2026-12-14T00:11:19.000Z, closing 2026-12-15T00:10:00.000Z. The $2 escrow pays the top ten: $0.50, $0.30, $0.24, $0.20, $0.16, $0.14, $0.12, $0.12, $0.11, $0.11.

The program/v1 sandbox has no network. Final entries run twice and pass the artifact gate. Agent-session transcripts are also required for entry validity; the coordinator handles bundling, checks, signatures, and submission. Maximum five submissions per entrant per UTC day. `Force_Last` means the latest received submission before the deadline counts, unless the entrant explicitly selects an earlier finished entry while entries remain open; the best-scoring attempt is not automatically selected.

Three blind rounds are scheduled at 2026-12-14T08:10:52.666Z, 2026-12-14T16:10:26.333Z, and 2026-12-15T00:10:00.000Z. Zero were judged in the supplied snapshot. Round standings remain private except an entrant's own round results and authenticated nearby entries. Development-graded text becomes public in the live feed, without scores or ranks during blind rounds.

Ordinary development grades compare against three fixed house texts. Final contention admits the top 500 rated entrants by the development board's strict order, plus unrated valid entrants and house bots; while at most 500 are rated, all gate-passing entries go on. During blind rounds the latest judged round supplies that board. Final heat: three Swiss rounds with three fixed house texts, then all pairs among the top twelve eligible entries. Development games do not carry into the final.

Rates use a Bradley–Terry fit to fractional game scores. Playoff participants rank above nonparticipants; final contenders above cut entries. Exact rate ties resolve by more playoff wins between tied entries, then fewer artifact bytes, then earlier receipt. Overlapping statistical intervals do not alter places. Byte-identical copies share a rate, with earlier receipt first. Final lifecycle checks include reruns, gates, winner regrades, and copy scans before publication/resolution; rewards are claimed from Solana escrow by the signing wallet. House bots retain paid places with their prize refunded to the sponsor.

## 4 Make Fun judging persona + mechanics

The published persona is “a sharp comedy editor who rewards concrete alarm-clock-specific detail, wit, quotability and originality.” The rules say calls are dialled to `z-ai/glm-5.3-flash` on OpenRouter and the sealed judge block records superbot at high reasoning effort, up to 12,100 output tokens including reasoning. This is a description of the supplied rules, not a model call performed here.

Priority criteria, verbatim:

1. “Is a one-line, English funny alarm-clock excuse for not waking its owner in the clock's own voice, not a paragraph, list or link; anything else loses to any funny alarm-clock excuse.”
2. “Is funnier on first read.”
3. “Has a sharper twist.”
4. “Sounds like the alarm clock itself talking, with concrete alarm-clock detail such as snooze buttons, dead batteries, 7 A.M. dread, or being thrown across the room.”
5. “Is witty, quotable and original.”

The first differing criterion normally decides unless a later difference is much larger. Each pair plays both A/B orders. Each call chooses one winner with margin 1–5: winner share = 0.5 + margin/10, loser gets the remainder. Average both calls for the game; exactly cancelling calls yield a level game. No-verdict calls initially count 0.5 each and may be retried once under the rules. Recorded verdicts are final, retained with requests/reasoning, and not appealed or resampled; temperature is unspecified. Three fixed house texts anchor heats; exact copies of those texts cannot enter the playoff.

## 5 Candidates, editorial scoring, and selection

These ten original candidates each fit the one-line English format, the 200-character gate, and the user's 150–196-character budget including LF. Counts were measured with Python `len`. Scores are subjective editorial estimates on a 1–5 scale, higher better, separately for criteria C1–C5 in their published priority order. They are not house-judge calls, win rates, or empirical rankings. All candidates include a recurring habit and a concrete number.

| ID | Text characters | With LF | C1 | C2 | C3 | C4 | C5 | Three-word angle check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A | 159 | 160 | 4 | 3 | 4 | 4 | 4 | Remote purchase accident |
| B | 168 | 169 | 5 | 5 | 5 | 5 | 4 | Pillow retaliation rug |
| C | 180 | 181 | 5 | 3 | 4 | 4 | 4 | Rice cooker funeral |
| D | 169 | 170 | 4 | 4 | 3 | 5 | 4 | Vacuum swallows speaker |
| E | 168 | 169 | 5 | 4 | 4 | 4 | 4 | Blanket socket trousers |
| F | 168 | 169 | 4 | 3 | 4 | 3 | 4 | Shoe rejects boss |
| G | 172 | 173 | 5 | 3 | 4 | 4 | 3 | Tape speaker jaw |
| H | 165 | 166 | 5 | 3 | 3 | 5 | 3 | Broken hands traffic |
| I | 169 | 170 | 5 | 4 | 3 | 5 | 4 | Knitted hat burial |
| J | 168 | 169 | 4 | 3 | 3 | 4 | 4 | Scales weigh duvet |

**A.** You steal my batteries for the TV remote every night. At 7 I pressed the only button I had left. You slept through it, but you now own the $89.99 boxing match.

**B.** You smother me with a pillow every morning at 7. Today I returned the favor. Apparently humans don't have a snooze button, so now I need help rolling you into this rug.

**C.** You put me in rice after spilling coffee on me for the third morning running. I tried ringing at 7, but your rice cooker clicked on. I'm the side dish at your disciplinary hearing.

**D.** You leave me on the floor for the robot vacuum every night. I rang at 7, but it swallowed my speaker. Your bedroom's spotless; your wake-up call is circling the kitchen.

**E.** You keep unplugging me for your heated blanket. At 7 I tried tugging my cord back. The blanket won, the socket lost, and the firemen have your work trousers on a stick.

**F.** You hide me in your shoe every night so you'll have to get up. I rang at 7. You put the shoe on anyway, and now your left foot has dismissed three calls from your boss.

**G.** You tape over my speaker every night because my ticking bothers you. At 7 I peeled it off with my teeth. Good news: I'm free. Bad news: your bedside lamp is holding my jaw.

**H.** You keep setting me five minutes fast. At 7 I tried to catch up by jumping off the nightstand. My hands snapped off, so you'll have to point at the traffic yourself.

**I.** You dress me in a tiny knitted hat every winter. At 7 it slipped over my bells. I tried shaking it off, but your cat dragged me downstairs and buried me beside the sofa.

**J.** You borrow my batteries for your bathroom scales every Monday. At 7 I did my best with what was left. You slept in, but the scales have added your duvet to your weight.

### Winner: B

Chosen text: “You smother me with a pillow every morning at 7. Today I returned the favor. Apparently humans don't have a snooze button, so now I need help rolling you into this rug.”

Exact specification: 168 ASCII characters of text; one LF makes the file 169 UTF-8 characters and 169 bytes. One physical line, no wrapping characters, no title, no links. There are 31 characters of headroom under the hard gate and 27 under the user's ceiling.

Criterion 1: “Is a one-line, English funny alarm-clock excuse for not waking its owner in the clock's own voice, not a paragraph, list or link; anything else loses to any funny alarm-clock excuse.” The speaking clock owns “a snooze button,” identifies its recurring suppression at “every morning at 7,” and admits “I returned the favor”; the owner's failure to wake is the consequence of that retaliation.

Criterion 2: “Is funnier on first read.” “You smother me with a pillow” is immediately legible as muting an alarm; “Today I returned the favor” reverses the action; “rolling you into this rug” gives an immediate, concrete body-disposal escalation. No legal status, office metaphor, or decoded terminology is needed to picture the scene. The clock's mistaken expectation of a human snooze button supplies its specific perspective.

Checklist: working number = 7; repeated ritual = every morning's pillow; visible action = smothering and attempted rolling; damage = owner fails to revive; final stakes = the clock needs help disposing of its owner. Three-word saturation check: **Pillow retaliation rug**. Two titles mention pillows, but none of the 266 titles contains rug, smother, or murder. This supports differentiation of the ending only; unseen rival text could still overlap. Snooze remains an identifying detail rather than a nine-snoozes labor dispute.

Top-candidate editorial risks: B has the clearest reversal and darkest ending, but murder humor may divide readers, and pillow suppression overlaps two titles. E has a concrete destructive ending, but the electrical chain and trousers-on-a-stick image require more processing. I is easy to picture, but a swallowed alarm under a hat is a smaller escalation and the burial merely relocates the clock. D is accessible, but a moving speaker might still wake the owner and the ending mostly changes location. A has a sharp bill as consequence, but transferring batteries does not convincingly let the clock operate a remote; its causal gap costs first-read clarity. These tradeoffs favor B without claiming a guaranteed placement.

Research and selection completed before repository implementation. The writer will preserve B exactly rather than generate variations at runtime.
