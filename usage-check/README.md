# Batch usage reconciliation

Compare planned units against actual recorded units and a user-supplied rate. Use clip, second or image units. Enter each job once, including retries as distinct jobs. All amounts use a single currency of your choice. Output is quantity times rate, excluding subscriptions or discounts. Rates in the sample are invented for testing. No API connection, live pricing or key required.

## Run locally

Requires Python 3.9 or newer. No packages, credentials or network connection needed. From this directory run `python run.py` for the worked example or `python run.py input.csv` with your own UTF-8 data. Save the output in a fresh file with `python run.py input.csv > result.csv` in a UTF-8 shell.

Use exactly the columns in `example.csv`, in the same order. Use comma separators, decimal points and plain identifiers. Limit input to 10,000 rows. Example values are synthetic. Compare the output with `expected.csv` before using your own data.

Project website [https://rendermux.com/](https://rendermux.com/).
