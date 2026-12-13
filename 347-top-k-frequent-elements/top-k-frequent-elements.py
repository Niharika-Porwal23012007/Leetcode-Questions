class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq_map= Counter(nums)
        min_heap = []
        for nums ,count in freq_map.items():
            heapq.heappush(min_heap,(count,nums))
            if len(min_heap) > k :
                heapq.heappop(min_heap)
        return[nums for count , nums in min_heap ]
        