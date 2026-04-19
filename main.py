import tkinter as tk
from tkinter import ttk


def expected_remaining_random(n, k, price_random) -> tuple:
    if k >= n:
        return 0, 0

    expected_boxes = sum(n / (n - i) for i in range(k, n))
    expected_cost = expected_boxes * price_random
    return expected_boxes, expected_cost

def optimal_strategy(n, k, price_random, price_curated):
    total_cost = 0

    random_boxes = 0.0   # expected value
    curated_boxes = 0    # exact count

    switch_point = None

    for current in range(k, n):
        remaining = n - current

        cost_random = (n / remaining) * price_random

        if cost_random < price_curated:
            total_cost += cost_random
            random_boxes += n / remaining
        else:
            total_cost += price_curated
            curated_boxes += 1

            if switch_point is None:
                switch_point = current

    total_boxes = random_boxes + curated_boxes

    return total_cost, total_boxes, random_boxes, curated_boxes, switch_point

def fmt(x):
    if isinstance(x, int):
        return f"{x:,}".replace(",", "'")
    return f"{x:,.2f}".replace(",", "'")

def calculate(*_):
    try:
        # total amount
        n = int(entry_n.get())
        # already collected
        k = int(entry_k.get())
        price_random = float(entry_random.get())
        price_curated = float(entry_curated.get())

        if n <= 0 or k < 0 or k > n:
            raise ValueError("Invalid values")

        # Random only (remaining)
        rand_boxes, rand_cost = expected_remaining_random(n, k, price_random)

        # Optimal mix
        opt_cost, opt_boxes, rand_boxes_opt, cur_boxes_opt, switch_point = optimal_strategy(
            n, k, price_random, price_curated
        )

        # Break-even for next item
        if k < n:
            next_random_cost = (n / (n - k)) * price_random
        else:
            next_random_cost = 0

        result_var.set(
            f"\n--- Remaining Collection ---\n"
            f"Already collected: {k}/{n}\n\n"
            f"Random only:\n"
            f"  Expected boxes: {fmt(rand_boxes)}\n"
            f"  Expected cost: {fmt(rand_cost)}\n\n"
            f"Optimal strategy:\n"
            f"  Boxes: {fmt(rand_boxes_opt)} (random) + {fmt(cur_boxes_opt)} (curated) = {fmt(opt_boxes)}\n"
            f"  Total cost: {fmt(opt_cost)}\n"
            f"  Switch at k: {switch_point if switch_point is not None else 'never'}\n\n"
            f"Next item:\n"
            f"  Random expected cost: {fmt(next_random_cost)}\n"
            f"  Curated price: {fmt(price_curated)}\n"
        )

    except Exception:
        result_var.set("Invalid input")


# GUI
root = tk.Tk()
root.title("Coupon Collector Calculator")

frame = ttk.Frame(root, padding=10)
frame.grid()

# Inputs
ttk.Label(frame, text="Total items (n):").grid(column=0, row=0)
entry_n = ttk.Entry(frame)
entry_n.grid(column=1, row=0)

ttk.Label(frame, text="Already collected (k):").grid(column=0, row=1)
entry_k = ttk.Entry(frame)
entry_k.grid(column=1, row=1)

ttk.Label(frame, text="Random box price:").grid(column=0, row=2)
entry_random = ttk.Entry(frame)
entry_random.grid(column=1, row=2)

ttk.Label(frame, text="Curated box price:").grid(column=0, row=3)
entry_curated = ttk.Entry(frame)
entry_curated.grid(column=1, row=3)

# Result
result_var = tk.StringVar()
ttk.Label(frame, textvariable=result_var, justify="left").grid(
    column=0, row=5, columnspan=2
)

# Auto-update on change
for entry in [entry_n, entry_k, entry_random, entry_curated]:
    entry.bind("<KeyRelease>", calculate)

# Optional: sensible defaults
entry_n.insert(0, "36")
entry_k.insert(0, "0")
entry_random.insert(0, "2000")
entry_curated.insert(0, "10000")

calculate()

root.mainloop()