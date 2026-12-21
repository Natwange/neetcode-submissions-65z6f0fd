class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        '''
        U: return index of target value in nums, if absent, return index where
        it would be inserted. Upper bound because all unique
        I: int array, int target
        O: int index
        
        M: lower bound binary

        P:
        # If target present, use standard binary search
        # If absent, search for first element greater that target
        '''

        l, r = 0, len(nums)

        while l < r:
            m = (l + r) // 2

            if nums[m] == target:
                return m
            elif nums[m] < target:
                l = m + 1
            else:
                r = m
        return r