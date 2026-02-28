import numpy as np
import pandas as pd

def simulate_btc_trading():
    # Parameters for simulation
    np.random.seed(123)
    days = 60
    start_price = 40000.0
    volatility = 0.04
    drift = 0.001

    # Geometric Brownian Motion simulation
    periodic_returns = np.random.normal(drift - 0.5 * volatility**2, volatility, days)
    price_path = start_price * np.exp(np.cumsum(periodic_returns))

    # Create DataFrame
    df = pd.DataFrame({'Price': price_path})
    df['MA7'] = df['Price'].rolling(window=7).mean()
    df['MA30'] = df['Price'].rolling(window=30).mean()

    # Trading variables
    initial_cash = 10000.0
    cash = initial_cash
    btc_held = 0.0

    print(f"{'Day':<5} | {'Price':<10} | {'MA7':<10} | {'MA30':<10} | {'Action':<10} | {'Portfolio Value':<15}")
    print("-" * 80)

    for i in range(len(df)):
        price = df.loc[i, 'Price']
        ma7 = df.loc[i, 'MA7']
        ma30 = df.loc[i, 'MA30']

        action = "HOLD"

        if i > 0:
            curr_ma7 = df.loc[i, 'MA7']
            curr_ma30 = df.loc[i, 'MA30']
            prev_ma7 = df.loc[i-1, 'MA7']
            prev_ma30 = df.loc[i-1, 'MA30']

            if not pd.isna(curr_ma7) and not pd.isna(curr_ma30) and \
               not pd.isna(prev_ma7) and not pd.isna(prev_ma30):

                # Golden Cross: MA7 crosses ABOVE MA30
                if prev_ma7 <= prev_ma30 and curr_ma7 > curr_ma30:
                    if cash > 0:
                        btc_held = cash / price
                        cash = 0.0
                        action = "BUY"

                # Death Cross: MA7 crosses BELOW MA30
                elif prev_ma7 >= prev_ma30 and curr_ma7 < curr_ma30:
                    if btc_held > 0:
                        cash = btc_held * price
                        btc_held = 0.0
                        action = "SELL"

        total_value = cash + (btc_held * price)
        ma7_str = f"{ma7:10.2f}" if not pd.isna(ma7) else "N/A"
        ma30_str = f"{ma30:10.2f}" if not pd.isna(ma30) else "N/A"

        print(f"{i+1:<5} | {price:10.2f} | {ma7_str:<10} | {ma30_str:<10} | {action:<10} | ${total_value:14.2f}")

    final_value = cash + (btc_held * df.iloc[-1]['Price'])
    profit_loss = final_value - initial_cash
    return_pct = (profit_loss / initial_cash) * 100

    print("-" * 80)
    print(f"Initial Investment: ${initial_cash:,.2f}")
    print(f"Final Portfolio Value: ${final_value:,.2f}")
    print(f"Net Profit/Loss: ${profit_loss:,.2f} ({return_pct:.2f}%)")

if __name__ == "__main__":
    simulate_btc_trading()
