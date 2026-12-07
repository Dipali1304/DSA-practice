#Find the length of the longest consecutive sequence in an unsorted array.

def longestConsecutive(nums):
    num_set = set(nums)
    longest = 0

    for num in num_set:
        if num - 1 not in num_set:
            count = 1
            current = num

            while current + 1 in num_set:
                current += 1
                count += 1

            longest = max(longest, count)

    return longest


nums = [100, 4, 200, 1, 3, 2]
print(longestConsecutive(nums))
