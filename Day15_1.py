# Given an array of distinct integers and a target number, 
# find all unique combinations where the chosen numbers add up to the target.

def combinationSum(candidates, target):
    result = []

    def backtrack(start, path, total):
        if total == target:
            result.append(path.copy())
            return

        if total > target:
            return

        for i in range(start, len(candidates)):
            path.append(candidates[i])

            backtrack(i, path, total + candidates[i])

            path.pop()

    backtrack(0, [], 0)
    return result


candidates = [2, 3, 6, 7]
target = 7

print(combinationSum(candidates, target))
