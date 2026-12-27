class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_list={}
        for ele in nums:
            freq_list[ele]=freq_list.get((ele),0)+1
            
        return sorted(freq_list, key=freq_list.get, reverse=True)[:k]
        