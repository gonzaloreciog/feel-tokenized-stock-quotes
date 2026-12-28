# Did tokenized stocks still show buy and sell prices on Christmas Day?

**Feel.cash · December 2026 · Market data note**

On December 25, 2026, [Nasdaq's US equities market was closed](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79). For a $1,000 order size, our onchain quote board still recorded both a buy price and a sell price in **391 of 396 observations**. Each observation was one token in one hour. Among the remaining five, one had only a sell price and four had neither price.

That count depends on size. At $100,000, we recorded both prices in **335 of 396** observations. A quote is indicative. Only a completed order could establish the price a trader paid or received.

[Download the comparison data](feel-christmas-stock-quotes-2026.csv) · [Check the calculations](reproduce.py) · [See the price board](https://feel.cash/tokenized-stock-prices) · [How Feel measures prices](https://feel.cash/tokenized-stock-prices/methodology)

## Four Fridays, the same contracts and hours

Each cell counts observations with both prices, out of 396. The three earlier Fridays had regular US trading sessions.

| Size | Dec 4 | Dec 11 | Dec 18 | Dec 25 |
| --- | ---: | ---: | ---: | ---: |
| $1,000 | 385 | 390 | 383 | 391 |
| $10,000 | 385 | 377 | 381 | 389 |
| $100,000 | 326 | 320 | 335 | 335 |

**Did a contract show both prices?** At $100,000, the answer changed in 40 of 396 observations. The same 315 showed both prices on December 18 and 25. Another 20 showed both only on December 18 and 20 others only on December 25. The other 41 lacked at least one price on both dates.

**Which prices were present?** This more detailed question has four possible answers. The rows below represent December 18, the columns December 25. Changes fall outside the diagonal.

| Dec 18 / Dec 25 at $100,000 | Both | Buy only | Sell only | Neither | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Both | 315 | 2 | 9 | 9 | 335 |
| Buy only | 4 | 6 | 3 | 0 | 13 |
| Sell only | 9 | 0 | 1 | 5 | 15 |
| Neither | 7 | 0 | 4 | 22 | 33 |
| Total | 335 | 8 | 17 | 36 | 396 |

**52 observations changed state.** They include the 40 that gained or lost a complete pair. In 12 more, the pair was incomplete on both dates. Five went from sell only to neither, four went from neither to sell only and three switched from buy only to sell only.

In an earlier version, the PDF described the 20 observations that lost a pair as having lost at least one price. That wording also fits the five sell-only observations that lost their quote and the three buy-only ones that changed sides. We have clarified the distinction. The CSVs are unchanged.

**Nine of the 66 contracts accounted for 54 of the 61 missing pairs on December 25 at $100,000.** Those nine never showed both prices in the six readings. Five had neither price throughout. Six of the nine had also gone without a pair in all 18 readings on the three earlier Fridays. At the other end, 51 contracts showed both prices in all six Christmas Day readings.

Changing size also changed which contracts had both prices. On December 25, 330 observations showed both prices at $1,000 and $100,000. Another 61 showed both only at the smaller size and five only at the larger size.

At $1,000, Christmas Day was one observation above the largest count on the other three Fridays. At $100,000, it matched December 18. These counts describe one holiday in a selected group of companies. They say little about how tokenized stocks generally behave during closures.

Grouping by company answers a different question. At $1,000, every one of the 66 company and hour combinations on December 25 had at least three issuers with both prices. At $100,000 that number was 65. In the one remaining case, at least one issuer still showed both prices.

## How close were the two prices?

We explored this question after checking coverage. For the $1,000 readings, we divided the buy price per share minus the sell price per share by their midpoint and multiplied by 10,000. One basis point (bp) is 0.01 percentage points. The comparison is **within a token**. The [weekend study](../weekends) instead compared buy prices across issuers.

First we kept the 363 rows with both prices on all four dates. A sell price sometimes exceeded the buy price, which can happen when separate quotes capture different moments. We excluded all 39 rows where that happened on at least one Friday. In the 324 remaining rows, we compared Christmas Day with the median of the three earlier Fridays for the very same token and hour.

| Treatment of observations with a higher sell price | Rows | Wider | Narrower | Median paired change |
| --- | ---: | ---: | ---: | ---: |
| Exclude the row for any such observation | 324 | 130 | 194 | −0.97 bp |
| Exclude a row if the sell price exceeds the buy by over 0.5% | 360 | 148 | 212 | −0.85 bp |
| Keep all rows with both prices | 363 | 150 | 213 | −0.84 bp |

In the first row, the median of the prior reference values was 15.26 bp and the median on December 25 was 12.85 bp. The paired change of −0.97 bp uses the difference **inside each row first**. Subtracting the two separate medians gives a different result. Keeping only complete comparisons can favor tokens that quote more consistently.

**The conclusion depends on the summary.** In those same 324 rows, the mean change was **+2.41 bp**. Larger increases pulled it above zero. Against December 4 alone, the counts split evenly, with 162 wider and 162 narrower. These results do not establish that trading became cheaper on Christmas Day.

A buy uses a fixed dollar amount. A sell uses a token quantity estimated from a reference price, so the two sides can refer to different share quantities. The readings exclude network and app fees. A negative value does not establish an arbitrage opportunity. We placed no orders.

## Sample and limitations

* We used the 66 contracts in the [earlier study](https://feel.cash/tokenized-stock-prices/methodology#weekend-study). For each of 11 companies there was one contract per issuer from Backpack, bStocks, Coinbase, Ondo, Robinhood and xStocks. This selects widely covered companies. Results for companies with fewer issuers may be very different.
* Each date covers six hourly periods starting at 10 a.m. through 3 p.m. in New York (15:00 to 21:00 UTC, end excluded). The first saved reading in each hour counts. The board requests buys and sells separately and timestamps the batch after collecting quotes. The same minutes need not line up across contracts or dates. The December 4, 11 and 18 controls overlap with our previous studies.
* We found a stored reading for every expected contract and hour, 1,584 in all across the four dates. A stored reading can have empty price fields. Our board can omit prices when a route does not return a quote, a size is skipped or a price fails a data-quality check. An empty field cannot establish that the token was untradeable.
* These are onchain quotes from the sources covered by Feel. They exclude direct issuer redemptions and centralized exchange order books. Companies share issuers, chains and market conditions. Repeated observations are related. One holiday cannot establish a recurring pattern or a causal effect.

## Check the data

Run `python3 -B reproduce.py` from this directory with Python 3.9 or later. No account, external package or network request is needed. The script checks the grid and prints the counts and sensitivity table.

The [comparison file](feel-christmas-stock-quotes-2026.csv) has 396 rows. Each row follows a single contract and clock hour across the four Fridays. `ticker` identifies the company and `hour_et` the starting hour in New York. `slot` just distinguishes the six contracts in that company and hour. Slots are assigned independently within each group. Never join a slot across hours or companies to infer an issuer.

* `dec25_1k` describes December 25 at $1,000. The other dates and sizes follow the same convention. Values `buy_only`, `sell_only` and `neither` record which sides had a price.
* `both`, `both_crossed` and `both_crossed_over_0.5pct` all count toward coverage. In the second case the sell price exceeded the buy price by up to 0.5%. In the last case the excess was larger.
* `dec25_1k_gap_bp` gives the signed difference as a share of the midpoint in basis points. Blank means a side was missing. Zero is an observed value.
The [second CSV](feel-christmas-contract-hours-2026.csv) groups the 66 contracts by the number of hours with both prices at $100,000 on December 25. Each row gives the count of contracts in the group. The last two columns count, respectively, those with zero pairs in the 18 earlier observations and those with neither price in any of the six holiday observations. These groups can overlap. This separate aggregate lets you check the concentration calculation. You cannot reconstruct it by matching slots from the first file.

Both files contain derived data. They omit the underlying price histories. Keep both CSV files next to the script.

Feel.cash offers trading in some of these tokens and earns fees. We used AI to help prepare the analysis, text and code. [Report a data issue](https://docs.feel.cash/more/status-and-support#report-a-data-error).

### Suggested citation

Feel.cash (2026). *Did tokenized stocks still show buy and sell prices on Christmas Day?* [Data and calculations](https://github.com/gonzaloreciog/feel-tokenized-stock-quotes/tree/v2026.12-christmas.1/christmas).
