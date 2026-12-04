class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        exist_nums = []
        
        for num in nums:
            if num in exist_nums:
                return True
            exist_nums.append(num)
        
        return False