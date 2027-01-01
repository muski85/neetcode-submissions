class Solution:
    def hasDuplicate(self, nums):
        clipboard = set()
        for item in nums:
            if item in clipboard:
                return True
            else:
                clipboard.add(item)
        else:
            return False

# print(Solution().hasDuplicate([1,2,3,4,5]))



        