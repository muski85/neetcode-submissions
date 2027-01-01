class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
      pairStore = {}
      for item in nums:
          pairStore[item] = pairStore.get(item, 0) + 1
      sorted_nums = sorted(pairStore, key=lambda x: pairStore[x], reverse=True)
      return sorted_nums[:k]
