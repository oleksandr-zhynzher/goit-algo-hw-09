import time
from typing import Dict


def find_coins_greedy(amount: int) -> Dict[int, int]:
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= count * coin
        if amount == 0:
            break
    
    return result


def find_min_coins(amount: int) -> Dict[int, int]:
    coins = [50, 25, 10, 5, 2, 1]
    
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    last_coin = [0] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin
    
    result = {}
    current_amount = amount
    
    while current_amount > 0:
        coin = last_coin[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin
    
    return result


def compare_algorithms(test_amounts: list) -> None:
    print("Порівняння ефективності алгоритмів")
    print(f"{'Сума':<15} {'Жадібний (мс)':<20} {'ДП (мс)':<20} {'Результат жадібного':<30} {'Результат ДП':<30}")
    
    for amount in test_amounts:
        start_time = time.perf_counter()
        greedy_result = find_coins_greedy(amount)
        greedy_time = (time.perf_counter() - start_time) * 1000
        
        start_time = time.perf_counter()
        dp_result = find_min_coins(amount)
        dp_time = (time.perf_counter() - start_time) * 1000
        
        greedy_count = sum(greedy_result.values())
        dp_count = sum(dp_result.values())
        
        print(f"{amount:<15} {greedy_time:<20.6f} {dp_time:<20.6f} "
              f"{str(greedy_result):<30} {str(dp_result):<30}")
        
        if greedy_count != dp_count:
            print(f"Відмінність: жадібний використав {greedy_count} монет, "
                  f"ДП використав {dp_count} монет (оптимально)")


if __name__ == "__main__":
    test_cases = [113, 50, 100, 200, 500, 1000, 5000]
    
    print("Тестування жадібного алгоритму:")
    for amount in [113, 50, 100]:
        result = find_coins_greedy(amount)
        print(f"Сума {amount}: {result}")
    
    print("\nТестування алгоритму динамічного програмування:")
    for amount in [113, 50, 100]:
        result = find_min_coins(amount)
        print(f"Сума {amount}: {result}")
    
    compare_algorithms(test_cases)

