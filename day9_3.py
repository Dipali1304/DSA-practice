#Return an array where each position contains the product of all other elements, 
#without using division.

def productExceptSelf(nums):
    n = len(nums)
    result = [1] * n

    left = 1

    for i in range(n):
        result[i] = left
        left *= nums[i]

    right = 1

    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= nums[i]

    return result


nums = [1, 2, 3, 4]

print(productExceptSelf(nums))
