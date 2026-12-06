class Solution(object):
    def subarraySum(self, nums, k):
        count = 0
        sum = 0
        map = {0: 1}

        for i in range(len(nums)):
            sum += nums[i]

            if sum-k in map:
                count += map[sum-k]

            map[sum] = map.get(sum, 0) + 1

        return count
        
        