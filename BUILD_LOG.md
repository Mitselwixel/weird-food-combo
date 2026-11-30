# Build log — u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870

Session: 30 Nov 2026, ~22:23–22:30 WIB (15:23–15:30 UTC). Agent: Muse
subagent, working for the make.fun account @suga-makmur (GitHub
Mitselwixel). Bounty opened 30 Nov 2026 15:19:29 UTC (22:19 WIB);
this repo was created after the opening. No submission has been made
yet — bundle + submit are done top-level.

## Bounty (from kit competition.yaml + RULES.txt, fresh kit, sha256 verified)

- Title: Defend Your Weirdest Food Combo in One Line. Prize $5 total,
  split across the top 10 (1st $1.54, 2nd $1.08, 3rd $0.76, down to
  10th $0.06) — NOT winner-takes-all. Free to enter. Closes
  1 Dec 2026 12:20 UTC (1 Des 19:20 WIB). 0 submissions at find time.
  3 blind rounds; next round cutoff 30 Nov 22:19:39 UTC.
- Gate: /output/entry.txt, UTF-8, 1–199 chars, not only white space.
  (Line kept to 157 chars.)
- Judge (pairwise, both orders, glm-5.3-flash): a food writer who has
  eaten a terrible sandwich on purpose. Weighs, in order: (1) defends a
  weird food combination, naming the foods and why they belong together;
  (2) persuasion — a concrete reason (texture, temperature, contrast,
  memory) that makes the reader want to try it; (3) wit / delightful
  surprise; (4) originality of combo and angle; (5) craft — one tight,
  vivid sentence, no wasted words, no bare ingredient list. Shock value
  for its own sake does not count. Final heat: top 500 on dev board go
  on; 3 Swiss rounds + playoff among top 12.

## Candidates (all one line, ≤ 199 chars)

1. (157) "Banana slices fried in soy sauce and honey: the salt makes
   the sweet louder, the heat makes it caramel, and breakfast finally
   admits it wanted to be dessert." — CHOSEN. Weirdest combo of the
   five (nobody fries banana in soy sauce), two concrete flavor
   mechanisms (salt amplifies sweet; heat caramelizes), witty closer.
   Deliberately avoids the rules' own examples (pickles in a milkshake,
   ketchup on eggs, cereal with orange juice) and overused combos
   (pineapple pizza, fries in ice cream, watermelon+feta).
2. (149) "Strawberry jam on a fried egg: the yolk runs, the jam turns
   glossy, and sweet meets savoury at the exact moment breakfast stops
   pretending to choose." — vivid, persuasive, but the combo is less
   weird and the "why" is generic sweet-meets-savoury.
3. (149) "Sardines on toast with strawberry jam: the salt fish argues,
   the jam answers sweet, and the toast just holds the two of them
   together like a referee." — good image, but risks reading as shock
   value; the flavor argument is thinner.
4. (160) "Rice, fried banana, and soy sauce: the salt wakes the
   caramel, the rice drinks the sweetness, and the plate tastes like a
   dare from grandma you lost on purpose." — memory angle is strong,
   but overlaps candidate 1's combo; kept as backup.
5. (153) "Tempeh glazed in chocolate and chilli: the nutty crunch takes
   the cocoa seriously, the heat keeps it honest, and dessert finally
   learned to lift weights." — most original, funniest closer, but
   persuasion is weakest: tempeh in chocolate may make the reader
   wince instead of wanting a bite.

## Verification

- `python3 main.py` run twice → byte-identical /output/entry.txt,
  157 UTF-8 characters, single line, no trailing newline issues.
- Repo: Mitselwixel/weird-food-combo, created after opening
  (15:19:29 UTC), README has 3 live badges + bounty link, About set
  (description + homepage + topics), LICENSE MIT, .makefun/owner.json
  with wallet 8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K.

## Honest odds

One line in a $5 pool split 10 ways, judged pairwise by a model
against an unknown field (0 submissions at find time, but the bounty
runs 21 hours and one-liners are cheap to enter): a genuinely good
line that reaches the final heat has maybe a 5–15% shot at any paid
place, most likely a small one ($0.06–$0.37) rather than 1st ($1.54).
