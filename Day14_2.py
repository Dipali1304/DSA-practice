# A robber wants to steal money from houses arranged in a row. 
# Each house contains some money. The robber cannot rob two adjacent houses.

def rob(nums):
    prev1 = 0
    prev2 = 0

    for money in nums:
        current = max(prev1, prev2 + money)
        prev2 = prev1
        prev1 = current

    return prev1


nums = [2, 7, 9, 3, 1]
print(rob(nums))
