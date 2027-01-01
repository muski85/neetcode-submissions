class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pairStore = {}
        for item in strs:
            key= "".join(sorted(item))
            pairStore[key] = pairStore.get(key, [])
            pairStore[key].append(item)
        return list(pairStore.values())
solution = Solution()
print(solution.groupAnagrams(["act","pots","tops","cat","stop","hat"]))