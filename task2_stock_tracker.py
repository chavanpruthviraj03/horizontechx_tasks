PRICES = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 370, "AMZN": 150}


def main():
    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks:", ", ".join(PRICES))
    print("Type 'done' when finished.\n")

    portfolio = {}  # stock -> quantity

    while True:
        name = input("Stock name: ").upper().strip()
        if name == "DONE":
            break
        if name not in PRICES:
            print("Unknown stock. Try one from the list.\n")
            continue
        try:
            qty = int(input(f"Quantity of {name}: "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("Please enter a positive whole number.\n")
            continue
        portfolio[name] = portfolio.get(name, 0) + qty

    if not portfolio:
        print("No stocks entered.")
        return

    total = 0
    lines = []
    for name, qty in portfolio.items():
        value = qty * PRICES[name]
        total += value
        lines.append(f"{name}: {qty} x ${PRICES[name]} = ${value}")

    lines.append(f"TOTAL INVESTMENT VALUE: ${total}")
    print("\n" + "\n".join(lines))

    # Optional: save to file
    if input("\nSave to portfolio.txt? (y/n): ").lower().strip() == "y":
        with open("portfolio.txt", "w") as f:
            f.write("\n".join(lines) + "\n")
        print("Saved to portfolio.txt")


if __name__ == "__main__":
    main()
