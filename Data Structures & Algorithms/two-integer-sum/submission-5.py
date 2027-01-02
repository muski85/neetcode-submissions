class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        scoresheet = {}
        for i, num in enumerate(nums):
            need = target - num
            if need in scoresheet:
                return [scoresheet[need], i]
            scoresheet[num] = i

solution = Solution()

print(solution.twoSum([1,2,3,3,5,6], 9))
