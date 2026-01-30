prices = [14, 45, 6, 7, 9, 22, 9, 11, 3, 4]

prices_len = len(prices)-1
cur_buy_price = prices[0]
cur_buy_pos = 0
cur_sell_price = 0
cur_sell_pos = 0

buy_dict = {}

for i, price in enumerate(prices[::-1]):
    buy_dict[price] = prices_len - i
    
print(f"{buy_dict=}")
sorted_buy_dict = dict(sorted(buy_dict.items()))
print(f"{sorted_buy_dict=}")

for i, price in enumerate(prices):
    if price < cur_buy_price:
        cur_buy_price = price
        cur_buy_pos = i

for i, price in enumerate(prices[cur_buy_pos+1:]):
    if price > cur_sell_price:
        cur_sell_price = price
        cur_sell_pos = cur_buy_pos+1 + i

profit = cur_sell_price - cur_buy_price

sell_dict = {}
for buy_price,buy_pos in sorted_buy_dict.items():
    fcur_sell_pos = buy_pos
    fcur_sell_price = prices[buy_pos]
    for i, sell_price in enumerate(prices[buy_pos+1:]):
        if sell_price > fcur_sell_price:
            fcur_sell_price = sell_price
            fcur_sell_pos = buy_pos+1 + i
    fprofit = fcur_sell_price - buy_price
    sell_dict[buy_price] = (buy_pos, fcur_sell_price, fcur_sell_pos, fprofit)

print(f"{sell_dict=}")

print('cur_buy_price', cur_buy_price)
print('cur_buy_pos', cur_buy_pos)
print('cur_sell_price', cur_sell_price)
print('cur_sell_pos', cur_sell_pos)
print('profit', profit)

profit_list = []
for buy_price, v in sell_dict.items():
    v_buy_pos       = v[0]
    v_sell_price    = v[1]
    v_sell_pos      = v[2]
    v_profit        = v[3]
    
    if v_profit > 0:
        profit_list += [(v_profit, buy_price, v_buy_pos, v_sell_price, v_sell_pos)]
print(f"{profit_list=}")
sorted_profit_list = sorted(profit_list)
print(f"{sorted_profit_list=}")
most_profitable = sorted_profit_list[-1]
print(f"{most_profitable=}")