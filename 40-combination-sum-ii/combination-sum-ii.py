class Solution:
    def combinationSum2(self, candidates, target):
        nums = sorted(x for x in candidates if x <= target)
        n = len(nums)

        # Precompute achievable suffix sums
        possible = [0] * (n + 1)
        possible[n] = 1

        for i in range(n - 1, -1, -1):
            tail = possible[i + 1]
            possible[i] = tail | (tail << nums[i])

        ans = []
        path = []

        def dfs(start, rem):
            if rem == 0:
                ans.append(path.copy())
                return

            for i in range(start, n):
                x = nums[i]

                if x > rem:
                    break

                if i > start and x == nums[i - 1]:
                    continue

                # Can the remaining elements complete this choice?
                if not (possible[i + 1] & (1 << (rem - x))):
                    continue

                path.append(x)
                dfs(i + 1, rem - x)
                path.pop()

        dfs(0, target)
        return ans