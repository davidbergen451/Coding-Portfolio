# Python Projects

A collection of Python applications covering interactive terminal gameplay, CSV data validation, and automated chart generation.

## Projects Included

- **[David's Adventure](./adventure-game/):** Text-based choose-your-path survival game with randomized encounters, inventory management, section checkpoints, and multiple endings.
- **[Sales Data Analysis](./sales_data/):** Data-cleaning pipeline that validates CSV records, logs malformed rows, summarizes regional and product revenue, and exports a monthly bar chart with `matplotlib`.

## How to Run

1. Make sure **Python 3.10+** is installed.
2. Run either project from the repository root:

```bash
# David's Adventure (no external libraries required)
python Python/adventure-game/main.py

# Sales Data Analysis (requires matplotlib for charting)
pip install matplotlib
python Python/sales_data/analysis.py
```
