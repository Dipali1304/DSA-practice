# Given an integer array, find the contiguous subarray with the largest sum and return that sum.

def maxSubArray(nums):
    current_sum = nums[0]
    maximum_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])

        maximum_sum = max(maximum_sum, current_sum)

    return maximum_sum


nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

print(maxSubArray(nums))
