# Given a string, find the length of the longest substring without repeating characters

def lengthOfLongestSubstring(s):
    char_index = {}
    left = 0
    maximum = 0

    for right in range(len(s)):
        if s[right] in char_index and char_index[s[right]] >= left:
            left = char_index[s[right]] + 1

        char_index[s[right]] = right

        maximum = max(maximum, right - left + 1)

    return maximum


s = "abcabcbb"
print(lengthOfLongestSubstring(s))
