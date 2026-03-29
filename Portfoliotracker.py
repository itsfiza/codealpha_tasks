import csv

# ─────────────────────────────────────────
#  STOCK PORTFOLIO TRACKER
#  Concepts: dictionary, input/output,
#             basic arithmetic, file handling
# ─────────────────────────────────────────

# Step 1: Hardcoded stock prices dictionary
STOCK_PRICES = {
    "AAPL":  180,
    "TSLA":  250,
    "GOOGL": 140,
    "AMZN":  175,
    "MSFT":  320,
    "META":  480,
}

# Step 2: Show available stocks to user
def show_available_stocks():
    print("\n📈 Available Stocks:")
    print("-" * 30)
    print(f"{'Symbol':<10} {'Price (USD)':>10}")
    print("-" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<10} ${price:>9}")
    print("-" * 30)

# Step 3: User inputs stock name and quantity
def get_portfolio():
    portfolio = {}
    print("\n📝 Enter your stock holdings.")
    print("   Type 'done' when finished.\n")

    while True:
        symbol = input("Enter stock symbol (or 'done'): ").upper().strip()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"⚠  '{symbol}' not found. "
                  f"Available: {', '.join(STOCK_PRICES.keys())}")
            continue

        try:
            qty = int(input(f"   How many shares of {symbol}? "))
            if qty <= 0:
                print("⚠  Please enter a positive number.")
                continue
        except ValueError:
            print("⚠  Invalid number. Try again.")
            continue

        portfolio[symbol] = portfolio.get(symbol, 0) + qty
        print(f"✅ Added {qty} share(s) of {symbol}.")

    return portfolio

# Step 4: Calculate each stock's investment value
def calculate_portfolio(portfolio):
    results = []
    total = 0

    for symbol, qty in portfolio.items():
        price      = STOCK_PRICES[symbol]        # get price from dictionary
        investment = price * qty                 # basic arithmetic
        total     += investment
        results.append({
            "symbol":     symbol,
            "qty":        qty,
            "price":      price,
            "investment": investment,
        })

    return results, total

# ─────────────────────────────────────────
# Step 5: Display total investment value
#         (This is the required 3rd feature)
# ─────────────────────────────────────────
def display_total_investment(results, total):
    print("\n" + "=" * 52)
    print("          💰 TOTAL INVESTMENT SUMMARY")
    print("=" * 52)
    print(f"{'Stock':<8} {'Shares':>7} {'Price/Share':>12} {'Total Value':>12}")
    print("-" * 52)

    for row in results:
        print(f"{row['symbol']:<8} "
              f"{row['qty']:>7} "
              f"${row['price']:>11,} "
              f"${row['investment']:>11,}")

    print("-" * 52)
    print(f"{'💵 TOTAL INVESTMENT VALUE':>38}  ${total:>11,}")
    print("=" * 52)

# ─────────────────────────────────────────
# Step 6: Save result to .txt file
#         (This is the required 3rd feature)
# ─────────────────────────────────────────
def save_to_txt(results, total):
    filename = "portfolio_results.txt"

    with open(filename, "w", encoding="utf-8") as f:   # ← fix 1: utf-8
        f.write("=" * 45 + "\n")
        f.write("   STOCK PORTFOLIO - INVESTMENT REPORT\n")
        f.write("=" * 45 + "\n\n")

        f.write(f"{'Stock':<8} {'Shares':>6} {'Price':>10} {'Value':>12}\n")
        f.write("-" * 45 + "\n")

        for row in results:
            f.write(f"{row['symbol']:<8} "
                    f"{row['qty']:>6} "
                    f"${row['price']:>9,} "
                    f"${row['investment']:>11,}\n")

        f.write("-" * 45 + "\n")
        f.write(f"\n  TOTAL INVESTMENT VALUE : ${total:,}\n\n")  # ← fix 2: no emoji
        f.write("=" * 45 + "\n")
        f.write("  Report saved by Stock Portfolio Tracker\n")
        f.write("=" * 45 + "\n")

    print(f"\n✅ Report saved to '{filename}' successfully!")
    print(f"   Open '{filename}' to view your investment report.")
# ─────────────────────────────────────────
# Step 7: Optionally save to .csv as well
# ─────────────────────────────────────────
def save_to_csv(results, total):
    filename = "portfolio_results.csv"

    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["symbol", "qty", "price", "investment"])
        writer.writeheader()
        writer.writerows(results)
        writer.writerow({"symbol": "TOTAL", "qty": "", "price": "", "investment": total})

    print(f"✅ CSV report saved to '{filename}' successfully!")

# Step 8: Main runner
def run_tracker():
    print("=" * 52)
    print("       💼 STOCK PORTFOLIO TRACKER")
    print("=" * 52)

    # Show stocks
    show_available_stocks()

    # Collect user input (stock name + quantity)
    portfolio = get_portfolio()

    if not portfolio:
        print("\n⚠  No stocks entered. Exiting.")
        return

    # Calculate investment values
    results, total = calculate_portfolio(portfolio)

    # ✅ Display total investment value
    display_total_investment(results, total)

    # ✅ Save result to .txt file (always saved automatically)
    save_to_txt(results, total)

    # Optional: also save as .csv
    also_csv = input("\nAlso save as .csv file? (yes/no): ").lower().strip()
    if also_csv == "yes":
        save_to_csv(results, total)

    print("\n📊 Thank you for using Stock Portfolio Tracker!\n")

# ── Entry point ────────────────────────────
if __name__ == "__main__":
    run_tracker()
