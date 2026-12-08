class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        numToLetter = {2: "abc", 3: "def", 4: "ghi", 5: "jkl", 6: "mno", 7: "pqrs", 8: "tuv", 9: "wxyz"}

        res = []

        def dfs(i, combo):
            if i >= len(digits):
                res.append(combo)
                return
            
            digit = int(digits[i])

            for c in numToLetter[digit]:
                dfs(i + 1, combo + c)
        
        if len(digits) > 0:
            dfs(0, "")

        return res