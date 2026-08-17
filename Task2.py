import csv
from datetime import datetime


PRICES = {
	"AAPL": 180,
	"TSLA": 250,
	"GOOG": 135,
	"MSFT": 300,
	"AMZN": 130,
}


def prompt_holdings():
	print("Available tickers:", ", ".join(sorted(PRICES.keys())))
	holdings = []  # list of (symbol, quantity)
	while True:
		sym = input("Enter stock ticker (blank to finish): ").strip().upper()
		if not sym:
			break
		if sym not in PRICES:
			print(f"Unknown ticker '{sym}'. Choose from: {', '.join(sorted(PRICES.keys()))}")
			continue
		qty_str = input(f"Enter quantity for {sym}: ").strip()
		try:
			qty = float(qty_str)
			if qty <= 0:
				raise ValueError()
		except ValueError:
			print("Please enter a positive number for quantity.")
			continue
		holdings.append((sym, qty))
	return holdings


def compute_values(holdings):
	rows = []
	total = 0.0
	for sym, qty in holdings:
		price = PRICES[sym]
		value = price * qty
		rows.append((sym, price, qty, value))
		total += value
	return rows, total


def display(rows, total):
	if not rows:
		print("No holdings entered.")
		return
	print("\nPortfolio:")
	print(f"{'Ticker':<8}{'Price':>10}{'Qty':>12}{'Value':>12}")
	print('-' * 42)
	for sym, price, qty, value in rows:
		print(f"{sym:<8}{price:>10.2f}{qty:>12.2f}{value:>12.2f}")
	print('-' * 42)
	print(f"{'TOTAL':<8}{'':>10}{'':>12}{total:>12.2f}\n")


def save_csv(rows, total, filename):
	with open(filename, 'w', newline='') as f:
		writer = csv.writer(f)
		writer.writerow(["timestamp", datetime.now().isoformat()])
		writer.writerow(["ticker", "price", "quantity", "value"])
		for sym, price, qty, value in rows:
			writer.writerow([sym, price, qty, value])
		writer.writerow([])
		writer.writerow(["TOTAL", "", "", total])
	print(f"Saved CSV to {filename}")


def save_txt(rows, total, filename):
	with open(filename, 'w') as f:
		f.write(f"Portfolio snapshot: {datetime.now().isoformat()}\n\n")
		f.write(f"{'Ticker':<8}{'Price':>10}{'Qty':>12}{'Value':>12}\n")
		f.write('-' * 42 + '\n')
		for sym, price, qty, value in rows:
			f.write(f"{sym:<8}{price:>10.2f}{qty:>12.2f}{value:>12.2f}\n")
		f.write('-' * 42 + '\n')
		f.write(f"TOTAL:{total:>33.2f}\n")
	print(f"Saved text file to {filename}")


def main():
	print("Simple Stock Portfolio Tracker")
	holdings = prompt_holdings()
	rows, total = compute_values(holdings)
	display(rows, total)

	if rows:
		save = input("Save results to file? (y/n): ").strip().lower().startswith('y')
		if save:
			default_csv = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
			default_txt = default_csv.replace('.csv', '.txt')
			fmt = input("Choose format - csv or txt (default csv): ").strip().lower() or 'csv'
			if fmt == 'txt':
				fname = input(f"Enter filename (default {default_txt}): ").strip() or default_txt
				save_txt(rows, total, fname)
			else:
				fname = input(f"Enter filename (default {default_csv}): ").strip() or default_csv
				save_csv(rows, total, fname)


if __name__ == '__main__':
	main()

