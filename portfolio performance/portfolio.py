# 1. Create 'portfolio.py'.
# 2. Store portfolio positions in a dictionary structure.
# 3. Look up current ticker prices (from the sample CSV or live via requests/yfinance).
# 4. Calculate total invested capital vs current market value.
# 5. Write results into 'portfolio_summary.csv' using Python's built-in csv module.

import csv
from pathlib import Path

try:
    import yfinance as yf
except ImportError:
    yf = None

# Sample portfolio positions: ticker -> {shares, avg_cost}
PORTFOLIO: dict[str, dict[str, float]] = {
    "AAPL": {"shares": 10, "avg_cost": 165.00},
    "MSFT": {"shares": 5, "avg_cost": 380.00},
    "ADBE": {"shares": 4, "avg_cost": 510.00},
    "AMD": {"shares": 15, "avg_cost": 140.00},
}

# Fallback prices when live lookup is unavailable
FALLBACK_PRICES: dict[str, float] = {
    "AAPL": 189.50,
    "MSFT": 415.20,
    "ADBE": 495.80,
    "AMD": 162.40,
}


def load_constituents(filepath: Path) -> dict[str, str]:
    """Load ticker -> company name mapping from constituents.csv."""
    constituents: dict[str, str] = {}
    if not filepath.exists():
        return constituents
    with filepath.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            symbol = row.get("Symbol", "").strip()
            security = row.get("Security", "").strip()
            if symbol:
                constituents[symbol] = security
    return constituents


def get_current_price(ticker: str) -> float:
    """Look up current ticker price via yfinance, falling back to sample prices."""
    if yf is not None:
        try:
            data = yf.Ticker(ticker).history(period="1d")
            if not data.empty:
                return float(data["Close"].iloc[-1])
        except Exception:
            pass
    return FALLBACK_PRICES.get(ticker, 0.0)


def evaluate_portfolio(
    portfolio: dict[str, dict[str, float]],
    constituents: dict[str, str],
) -> tuple[list[dict[str, object]], float, float]:
    """Calculate invested capital, market value, and gain/loss for each position."""
    rows: list[dict[str, object]] = []
    total_invested = 0.0
    total_market_value = 0.0

    for ticker, pos in portfolio.items():
        shares = pos["shares"]
        avg_cost = pos["avg_cost"]
        current_price = get_current_price(ticker)

        invested = shares * avg_cost
        market_value = shares * current_price
        gain_loss = market_value - invested

        total_invested += invested
        total_market_value += market_value

        rows.append(
            {
                "Ticker": ticker,
                "Security": constituents.get(ticker, ticker),
                "Shares": shares,
                "Avg Cost": f"{avg_cost:.2f}",
                "Current Price": f"{current_price:.2f}",
                "Invested Capital": f"{invested:.2f}",
                "Market Value": f"{market_value:.2f}",
                "Gain/Loss": f"{gain_loss:.2f}",
            }
        )

    return rows, total_invested, total_market_value


def write_summary_csv(
    output_path: Path,
    rows: list[dict[str, object]],
    total_invested: float,
    total_market_value: float,
) -> None:
    """Write portfolio evaluation results to portfolio_summary.csv."""
    fieldnames = [
        "Ticker",
        "Security",
        "Shares",
        "Avg Cost",
        "Current Price",
        "Invested Capital",
        "Market Value",
        "Gain/Loss",
    ]
    total_gain_loss = total_market_value - total_invested

    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
        writer.writerow(
            {
                "Ticker": "TOTAL",
                "Security": "",
                "Shares": "",
                "Avg Cost": "",
                "Current Price": "",
                "Invested Capital": f"{total_invested:.2f}",
                "Market Value": f"{total_market_value:.2f}",
                "Gain/Loss": f"{total_gain_loss:.2f}",
            }
        )


def main() -> None:
    base_dir = Path(__file__).parent
    constituents = load_constituents(base_dir / "constituents.csv")
    rows, total_invested, total_market_value = evaluate_portfolio(PORTFOLIO, constituents)
    output_path = base_dir / "portfolio_summary.csv"
    write_summary_csv(output_path, rows, total_invested, total_market_value)

    total_gain_loss = total_market_value - total_invested
    print(f"Total Invested Capital: ${total_invested:,.2f}")
    print(f"Current Market Value:   ${total_market_value:,.2f}")
    print(f"Net Gain/Loss:          ${total_gain_loss:,.2f}")
    print(f"Summary written to: {output_path}")


if __name__ == "__main__":
    main()
