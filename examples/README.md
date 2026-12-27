# What changes when every issuer has to quote?

This [notebook](quote_dispersion.ipynb) compares two ways of measuring quoted price differences. It starts with fictional prices so you can check each calculation. You can then use the same controls on the [published hourly data](../feel-tokenized-stock-gaps-2026-12.csv).

## Try the fictional example

Run these commands from this folder on macOS or Linux. The package versions were tested with Python 3.13. Review the notebook before running it.

~~~sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/panel serve --address 127.0.0.1 --show quote_dispersion.ipynb
~~~

Installing the packages needs an internet connection. The example runs locally. Stop the server with Ctrl+C.

![Fictional example with six companies and 108 company-hours](synthetic.png)

1. Select **Exactly 6**. The requirement removes 88 of 108 company-hours. Flint has no qualifying hours.
2. Select **Dune**. Its four remaining hours have a median high-to-low range of 5.24% at $100,000. Keeping the issuer with the lowest $1,000 quote has a median premium of 4.28% in these hours.
3. Select **Flint**. The panel explains why there is no estimate. Choose **3+ issuers** to restore its observations.

## Explore the historical comparisons

Open the notebook in a local Jupyter environment with the packages listed above, using this folder as its working directory. Run the existing cells, then add a cell with the following code.

~~~python
observed = load_local("../feel-tokenized-stock-gaps-2026-12.csv")
for six_only in (False, True):
    sample = select_sample(observed, six_only)
    print(len(sample), sample.ticker.nunique(), int(sample.cheapest_changed.sum()))
    print(sample[[*GAPS, "extra_100k_pct"]].median().round(4))
dashboard(observed)
~~~

The first row of counts should read **1,184 comparisons, 11 companies, 896 changes of lowest-priced issuer**. Requiring six issuers at each amount leaves **516 comparisons, 8 companies and 383 changes**. The two samples contain different companies and hours. You cannot attribute the difference in medians solely to the number of issuers.

![Historical sample for 11 companies. At $100,000 the median range was 3.43% and the median premium for keeping the lowest-priced $1,000 issuer was 0.14%.](study.png)

The historical image adds the source, dates and disclosure to the notebook display. Use [the standard-library scripts](../README.md#reproduce-the-summary) for the numerical results without installing visualization packages.

These are indicative buy quotes during regular US equity hours, November 30 to December 24, 2026. Individual quotes can be minutes apart. The underlying tokens can carry different rights. Network costs and app fees are excluded. [Study design, data and limitations](https://feel.cash/tokenized-stock-prices/methodology#order-size-study).

Feel.cash produced the study and earns fees on trades in its app. This teaching example was developed with AI assistance.
