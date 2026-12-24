# The Wisp Open — Golf Card

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/jephanz/wisp-open-golf-card-20261224/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/jephanz/wisp-open-golf-card-20261224/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

An official scorecard for **The Wisp Open**, a ten-hole code-golf round
played by golfer **jephanz09**, where bytes are strokes and lower wins.
Nine holes finished under par and one — Number spiral, +92 — honestly
over, for a total of **2,660 bytes against a par of 3,540: 880 under par**.

| # | Hole | Bytes | Par | +/− |
|---|------|------:|----:|----:|
| 1 | Add what you can (sum) | 85 | 170 | −85 |
| 2 | Fizz by the rules (fizz) | 159 | 234 | −75 |
| 3 | Letter count (letters) | 191 | 227 | −36 |
| 4 | Look and say (say) | 189 | 250 | −61 |
| 5 | Roman sum (roman) | 333 | 406 | −73 |
| 6 | Number spiral (spiral) | 330 | 238 | +92 |
| 7 | Game of life (life) | 354 | 511 | −157 |
| 8 | Prime factors (factors) | 187 | 315 | −128 |
| 9 | The way out (maze) | 470 | 596 | −126 |
| 10 | The calculator (calc) | 362 | 593 | −231 |
| | **Total** | **2660** | **3540** | **−880** |

## How it works

The 1024×1024 scorecard ships in this repository as `entry.png`.
`main.py` is a small standard-library-only Python program (no third-party
imports, no network) that copies that image to
`$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`,
creating the output directory if needed.

## Run

```sh
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

---

Built for the make.fun bounty
[Draw Your Wisp Open Golf Card](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
by [jephanz](https://github.com/jephanz). Licensed under the MIT License —
see [LICENSE](LICENSE).
