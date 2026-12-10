from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        freq = dict(freq.most_common(k))
        final_list = []
        for key in freq:
            final_list.append(key)
        return final_list
        
        
        


        

        
        
        