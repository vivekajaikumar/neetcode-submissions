from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq = dict(Counter(nums))
        for number,count in freq.items():
            if  count > 1 :
                return True
                break
            else:
                continue
        return False