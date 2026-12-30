# Given an integer array nums of length n, where each element is between 1 and n, find all elements that appear twice

def findDuplicates(nums):
    result = []

    for num in nums:
        index = abs(num) - 1

        if nums[index] < 0:
            result.append(abs(num))
        else:
            nums[index] = -nums[index]

    return result


nums = [4, 3, 2, 7, 8, 2, 3, 1]

print(findDuplicates(nums))
