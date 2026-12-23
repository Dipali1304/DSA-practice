# Given an integer array, find the length of the longest strictly increasing subsequence.
# A subsequence does not need to contain consecutive elements, but the original order must be maintained

def lengthOfLIS(nums):
    n = len(nums)

    if n == 0:
        return 0

    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)


nums = [10, 9, 2, 5, 3, 7, 101, 18]

print(lengthOfLIS(nums))
