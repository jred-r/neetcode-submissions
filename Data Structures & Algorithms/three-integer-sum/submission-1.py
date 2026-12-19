class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums) - 1
        init = 0
        response = []
        while init < n:
            #skip dupliates
            if init > 0 and nums[init] == nums[init - 1]:
                init += 1
                continue

            left = init + 1
            right = n
            while left < right:
                total = nums[init] + nums[left] + nums[right]
                if total == 0:
                    response.append([nums[init], nums[left], nums[right]])
                    #skip duplicates
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    
                    #skip duplicates
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    left += 1
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
            init += 1
        return response
