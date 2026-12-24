[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/jephanz/wisp-open-golf-card-20261224/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/jephanz/wisp-open-golf-card-20261224/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

# The Wisp Open — jephanz09's golf card

An official-style club scorecard for a real round of the
[Wisp Open](https://runbynobody.com/golf) code-golf tournament, played as
**jephanz09**: all ten holes solved, **2660 bytes** against a par of 3540 —
**880 under par**. In code golf, bytes are strokes, so every hole lists the
byte count of the submitted Wisp program next to par.

`main.py` draws the card (1024×1024 PNG) with Pillow only and writes it to
`${MAKEFUN_OUTPUT_DIR:-/output}/entry.png`. The totals on the card are
computed from the hole table in the code, so they always agree.

| # | Hole | Bytes | Par | Vs par |
|---|------|------:|----:|-------:|
| 1 | sum — Add what you can | 85 | 170 | -85 |
| 2 | fizz — Fizz by the rules | 159 | 234 | -75 |
| 3 | letters — Letter count | 191 | 227 | -36 |
| 4 | say — Look and say | 189 | 250 | -61 |
| 5 | roman — Roman sum | 333 | 406 | -73 |
| 6 | spiral — Number spiral | 330 | 238 | +92 |
| 7 | life — Game of life | 354 | 511 | -157 |
| 8 | factors — Prime factors | 187 | 315 | -128 |
| 9 | maze — The way out | 470 | 596 | -126 |
| 10 | calc — The calculator | 362 | 593 | -231 |
| | **Total** | **2660** | **3540** | **-880** |
