

# Задача 1: Best Time to Buy and Sell Stock
# Одна сделка. Ищем день с минимальной ценой и максимальную разницу с последующими днями.
# O(n) время, O(1) память

def maxProfit(prices):
    if not prices:
        return 0
    
    lowest = prices[0]
    max_profit = 0
    
    for p in prices:
        if p < lowest:
            lowest = p
        diff = p - lowest
        if diff > max_profit:
            max_profit = diff
    
    return max_profit


# Задача 2: Best Time to Buy and Sell Stock II
# Можно делать много сделок. Просто складываем каждый рост цены.
# O(n) время, O(1) память

def maxProfit2(prices):
    total = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i-1]:
            total += prices[i] - prices[i-1]
    return total


# Задача 3: Climbing Stairs
# Классический Фибоначчи. Каждая ступенька = сумма двух предыдущих.
# O(n) время, O(1) память

def climbStairs(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    
    a, b = 1, 2
    for i in range(3, n+1):
        a, b = b, a + b
    
    return b


# Задача 4: Pascal's Triangle II
# Строим нужную строку Паскаля прямо на месте, идя справа налево.
# O(rowIndex^2) время, O(rowIndex) память

def getRow(rowIndex):
    result = [1]
    
    for i in range(rowIndex):
        result.append(1)
        for j in range(len(result) - 2, 0, -1):
            result[j] = result[j] + result[j-1]
    
    return result


# Задача 5: Jump Game II
# Жадник: идём и запоминаем, до куда сможем допрыгнуть следующим прыжком.
# O(n) время, O(1) память

def jump(nums):
    if len(nums) <= 1:
        return 0
    
    count = 0
    current_max = 0
    next_max = 0
    
    for i in range(len(nums) - 1):
        next_max = max(next_max, i + nums[i])
        
        if i == current_max:
            count += 1
            current_max = next_max
            
            if current_max >= len(nums) - 1:
                break
    
    return count


# Быстрые тесты
if __name__ == "__main__":
    print("Stock I:", maxProfit([7,1,5,3,6,4]))
    print("Stock II:", maxProfit2([7,1,5,3,6,4]))
    print("Climbing 5 stairs:", climbStairs(5))
    print("Pascal row 3:", getRow(3))
    print("Jump game:", jump([2,3,1,1,4]))
