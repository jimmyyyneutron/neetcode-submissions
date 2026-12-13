class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        result = []
        subset = []

        def backtrack(i , total):
            if total == target :
                result.append(subset[:])
                return 
            if total > target or i == len(nums):              # خلصت قرارات
                return

            subset.append(nums[i])          # 1) خد الرقم
            backtrack(i , total + nums[i] )                #    وكمّل
            subset.pop()                    # 2) ارجع: شيله

            backtrack(i + 1 , total)                # 3) متاخدهوش وكمّل

        backtrack(0 , 0)
        return result