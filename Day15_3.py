# Given two strings s and t, 
# find the smallest substring of s that contains all characters of t, including duplicates.

from collections import Counter

def minWindow(s, t):
    if not s or not t:
        return ""

    required = Counter(t)
    window = {}

    left = 0
    formed = 0
    required_count = len(required)

    min_len = float('inf')
    result = ""

    for right in range(len(s)):
        char = s[right]
        window[char] = window.get(char, 0) + 1

        if char in required and window[char] == required[char]:
            formed += 1

        while formed == required_count:
            if right - left + 1 < min_len:
                min_len = right - left + 1
                result = s[left:right + 1]

            left_char = s[left]
            window[left_char] -= 1

            if (left_char in required and
                window[left_char] < required[left_char]):
                formed -= 1

            left += 1

    return result


s = "ADOBECODEBANC"
t = "ABC"

print(minWindow(s, t))
