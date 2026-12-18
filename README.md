# Quantitative Research Laboratory

Analyze a dated series locally with Python 3.11+. The bundled six observations are synthetic.

## Quick start on Windows

From the repository folder in PowerShell run

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe lab.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Open reports/sample.png for the chart and reports/sample.json for summary statistics.
The cleaned series is in data/processed/sample.csv.

## Example results

The six synthetic values rise from 100 to 107. The trailing mean starts at the third observation because it needs three values.

![Observed values and their trailing mean over six days](docs/series.png)

The [calibration experiment](research/calibration.md) uses a separate synthetic sensor dataset. The fitted line missed the two held-out readings by one unit each. The training mean missed each by six. This tiny example illustrates error measurement.

![Mean absolute error in sensor units for a fitted line (1) and training mean (6)](docs/errors.png)

## Import historical data

Save one series as data/raw/history.csv with headers date,value and at least three distinct YYYY-MM-DD dates with finite numeric values. Run the same lab.py command with data/raw/history.csv appended. Record the provider, units, date range and adjustments in research. The importer sorts rows and rejects duplicate dates. It leaves gaps unfilled.

Change is the difference from the previous observation. The trailing mean includes the current and two preceding observations. The fitted slope uses elapsed calendar days. These are descriptive statistics. The separate experiment.py compares forecast errors on synthetic data.

Reports with the same input stem are replaced. Local raw CSVs and generated files are ignored by Git. No external feed or account is required.

## Statistical experiments

Run `python -m experiments.calibration` in your Python environment.
See [the worked example](research/calibration.md) or copy the [study template](research/template.md).
Run `python -m unittest discover -s tests -v` to check the calculations and file pipeline.
The Research checks workflow runs these tests and the example on pushes and pull requests.
A passing check covers the cases tested. It does not guarantee accuracy for every dataset.

## Sharing work

Keep sensitive files outside the repository. The ignore rules cover common local data, secrets and generated reports. Review staged changes before committing. Files already tracked remain tracked.

## License

[MIT License](LICENSE)
