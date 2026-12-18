
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        rSum = 0
        sol = []
        temp = []
        lenCandidates = len(candidates)

        def choose(i: int) -> None:
            nonlocal rSum

            if rSum == target:
                sol.append(temp.copy())
                return

            if rSum > target or i >= lenCandidates:
                return

            # Choose current element
            temp.append(candidates[i])
            rSum += candidates[i]

            choose(i + 1)

            temp.pop()
            rSum -= candidates[i]

            # Skip current element and all its duplicates
            next_i = i + 1
            while next_i < lenCandidates and candidates[next_i] == candidates[i]:
                next_i += 1

            choose(next_i)

        choose(0)
        return sol
