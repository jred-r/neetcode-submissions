class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        count_zero = 0
        num_product = 1

        for num in nums:
            if num == 0:
                count_zero += 1
            else:
                num_product *= num
            if count_zero > 1:
                return [0] * n

        response = []
        for num in nums:
            if count_zero == 1:
                response.append(num_product if num == 0 else 0)
            else:
                response.append(num_product // num)

        return response
