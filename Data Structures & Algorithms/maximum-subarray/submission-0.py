class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1 :
            return nums[0]
        sum = 0
        fsum = 0
        for i in nums :
            if i == max(nums) :
                sum += i
                nums.pop(i)
                if sum > fsum :
                    fsum = sum 
        return fsum
