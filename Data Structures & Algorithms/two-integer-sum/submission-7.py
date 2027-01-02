class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        scoresheet = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in scoresheet:
                return [scoresheet[diff], i]
            scoresheet[n] = i
        
   
solution = Solution()


print(solution.twoSum([1,2,3,4],5))