# Given an array representing vertical lines, 
# find two lines that together with the x-axis can hold the maximum amount of water

def maxArea(height):
    left = 0
    right = len(height) - 1
    maximum = 0

    while left < right:
        width = right - left
        h = min(height[left], height[right])

        area = width * h
        maximum = max(maximum, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return maximum


height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
print(maxArea(height))
