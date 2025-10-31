import matplotlib.pyplot as plt
import pandas as pd

# Parameters
fair_value = 40
initial_bid = 20
initial_ask = 80
reset_ask = 100
human_entry_price = 21
trigger_price = fair_value * 1.2  # 48

# Simulation
time = []
bid_prices = []
ask_prices = []
trade_prices = []
liquidity_scores = []
implied_vols = []

current_bid = initial_bid
current_ask = initial_ask
human_price = human_entry_price

for t in range(30):
    time.append(t)

    # Algo behavior
    if human_price < trigger_price:
        current_bid = human_price + 1
        trade_price = human_price
        human_price += 1
    else:
        trade_price = human_price
        current_bid = initial_bid
        current_ask = reset_ask
        human_price = None  # Human exits

    # Liquidity and IV
    spread = current_ask - current_bid
    liquidity = 1 / spread if spread != 0 else 0
    implied_vol = spread / fair_value

    bid_prices.append(current_bid)
    ask_prices.append(current_ask)
    trade_prices.append(trade_price)
    liquidity_scores.append(liquidity)
    implied_vols.append(implied_vol)

# Plotting
fig, axs = plt.subplots(3, 1, figsize=(10, 12), sharex=True)

# Market Prices
axs[0].plot(time, bid_prices, label='Bid Price', color='green')
axs[0].plot(time, ask_prices, label='Ask Price', color='red')
axs[0].plot(time, trade_prices, label='Trade Price', color='blue', linestyle='--')
axs[0].axhline(fair_value, color='gray', linestyle=':', label='Fair Value')
axs[0].set_title('Option Market Prices Over Time')
axs[0].legend()
axs[0].grid(True)

# Liquidity
axs[1].plot(time, liquidity_scores, label='Liquidity Score', color='purple')
axs[1].set_title('Liquidity Score (Inverse of Spread)')
axs[1].legend()
axs[1].grid(True)

# Implied Volatility
axs[2].plot(time, implied_vols, label='Implied Volatility', color='orange')
axs[2].set_title('Implied Volatility Over Time')
axs[2].legend()
axs[2].grid(True)

plt.xlabel('Time')
plt.tight_layout()
plt.show()
