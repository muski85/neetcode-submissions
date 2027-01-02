class Solution:
    def isAnagram(self, s, t):
       scorecard = {}
       if len(s) != len (t):
         return False
       for item in s:
        scorecard[item] = scorecard.get(item,0) + 1
       for item in t:
        scorecard[item] = scorecard.get(item,0) - 1
       for val in scorecard.values():
        if val != 0:
            return False
       return True
s = "rat"
t = "car"

print(Solution().isAnagram(s,t))



        