class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        occ = {}
        for num in nums:
            occ[num] = occ.get(num, 0) + 1
        d = [[] for _ in range(n + 1)]
        for num, freq in occ.items():
            d[freq].append(num)

        res = []
        for freq in range(n, 0, -1):
            for num in d[freq]:
                res.append(num)
                if len(res) == k:
                    return res