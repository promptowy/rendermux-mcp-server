# Frame-accurate edit handoff

Turn a list of source clips into a consecutive cut list. Use one integer frame rate for the project, from 1 to 120 fps. Source in is inclusive and out is exclusive. Short handles before or after a cut are highlighted for the editor. Output timecode is non-drop, starts at zero and assumes hard cuts. No clips need to be uploaded.

## Run locally

Requires Python 3.9 or newer. No packages, credentials or network connection needed. From this directory run `python run.py` for the worked example or `python run.py input.csv` with your own UTF-8 data. Save the output in a fresh file with `python run.py input.csv > result.csv` in a UTF-8 shell.

Use exactly the columns in `example.csv`, in the same order. Use comma separators, decimal points and plain identifiers. Limit input to 10,000 rows. Example values are synthetic. Compare the output with `expected.csv` before using your own data.

Project website [https://shotfloor.com/](https://shotfloor.com/).
