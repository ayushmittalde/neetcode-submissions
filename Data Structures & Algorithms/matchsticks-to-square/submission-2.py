class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:

        target = sum(matchsticks)

        if target % 4 != 0:
            return False

        target //= 4

        matchsticks.sort()
        n = len(matchsticks)

        if matchsticks[-1] > target:
            return False

        inUse = [False] * n

        def dfs(start, rSum, count):

            # Three sides completed means the fourth
            # must also have the correct sum.
            if count == 3:
                return True

            # Current side completed: start building next side
            if rSum == target:
                return dfs(0, 0, count + 1)

            last = None

            for i in range(start, n):

                if inUse[i]:
                    continue

                # Avoid duplicate combinations
                if matchsticks[i] == last:
                    continue

                if rSum + matchsticks[i] > target:
                    break

                inUse[i] = True

                if dfs(i + 1, rSum + matchsticks[i], count):
                    return True

                inUse[i] = False

                last = matchsticks[i]

            return False

        return dfs(0, 0, 0)