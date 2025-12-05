import matplotlib.pyplot as plt


class InvestmentOptimizer:
    def max_profit_1d(self, stocks, budget):
        dp = [0] * (budget + 1)
        choice = [-1] * (budget + 1)

        for i, (cost, profit) in enumerate(stocks):
            for b in range(budget, cost - 1, -1):
                if dp[b - cost] + profit > dp[b]:
                    dp[b] = dp[b - cost] + profit
                    choice[b] = i

        selected = []
        b = budget
        while b > 0 and choice[b] != -1:
            i = choice[b]
            selected.append(i)
            b -= stocks[i][0]

        return dp[budget], selected[::-1], dp

    def max_profit_2d(self, stocks, bond_rate, total_budget, risk_limit):
        max_stock_invest = int(total_budget * risk_limit)
        n = len(stocks)
        dp = [[0] * (max_stock_invest + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            cost, profit = stocks[i - 1]
            for j in range(max_stock_invest + 1):
                if j >= cost:
                    dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - cost] + profit)
                else:
                    dp[i][j] = dp[i - 1][j]

        max_profit = 0
        best_stock_invest = 0
        for j in range(max_stock_invest + 1):
            profit = dp[n][j] + (total_budget - j) * bond_rate
            if profit > max_profit:
                max_profit = profit
                best_stock_invest = j

        bonds_amount = total_budget - best_stock_invest
        return max_profit, best_stock_invest, bonds_amount


def plot_profit_vs_budget(stocks, max_budget):
    optimizer = InvestmentOptimizer()
    budgets = list(range(max_budget + 1))
    profits = []

    for b in budgets:
        profit, _, _ = optimizer.max_profit_1d(stocks, b)
        profits.append(profit)

    plt.figure(figsize=(8, 5))
    plt.plot(budgets, profits, marker='o')
    plt.title("Зависимость максимальной прибыли от бюджета")
    plt.xlabel("Бюджет")
    plt.ylabel("Максимальная прибыль")
    plt.grid(True)
    plt.savefig("graphic.png")


if __name__ == "__main__":
    stocks = [(100, 10), (200, 30), (150, 20)]
    max_budget = 300

    profit_1d, selected_stocks, dp_array = InvestmentOptimizer().max_profit_1d(stocks, max_budget)
    print("Одномерное ДП:")
    print("Максимальная прибыль:", profit_1d)
    print("Выбранные акции:", selected_stocks)
    plot_profit_vs_budget(stocks, max_budget)


    profit_2d, stock_amount, bond_amount = InvestmentOptimizer().max_profit_2d(stocks, 0.05, 300, 0.5)
    print("\nДвумерное ДП:")
    print("Прибыль:", profit_2d)
    print("Вложения в акции:", stock_amount)
    print("Вложения в облигации:", bond_amount)
