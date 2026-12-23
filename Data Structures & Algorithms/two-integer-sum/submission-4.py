class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # Brute Force

        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i]+nums[j] == target and i!=j:
        #             return [i,j]

        # Use a dictionary to map the difference and check whether the difference exists in the dictionary

        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in seen:
                return [seen[complement], i]
            seen[nums[i]] = i