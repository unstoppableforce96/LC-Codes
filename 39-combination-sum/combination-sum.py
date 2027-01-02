class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        def dfs(current, remaining, index):
            if remaining == 0:
                result.append(current.copy())
                return
            if remaining < 0 or index == len(candidates):
                return
            
            #pick
            current.append(candidates[index])
            dfs(current, remaining - candidates[index], index)

            #backtrack
            current.pop()

            #not-pick
            dfs(current, remaining, index + 1)
        
        dfs([], target, 0)
        return result