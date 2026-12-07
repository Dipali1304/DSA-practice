#Count the number of continuous subarrays whose sum equals k

def subarraySum(nums, k):
    count = 0
    current_sum = 0

    freq = {0: 1}

    for num in nums:
        current_sum += num

        if current_sum - k in freq:
            count += freq[current_sum - k]

        freq[current_sum] = freq.get(current_sum, 0) + 1

    return count


nums = [1, 1, 1]
k = 2

print(subarraySum(nums, k))
