# Given an array where each element represents the maximum number of steps you can jump forward, 
# determine whether you can reach the last index.

def canJump(nums):
    max_reach = 0

    for i in range(len(nums)):
        if i > max_reach:
            return False

        max_reach = max(max_reach, i + nums[i])

        if max_reach >= len(nums) - 1:
            return True

    return True


nums = [2, 3, 1, 1, 4]
print(canJump(nums))
