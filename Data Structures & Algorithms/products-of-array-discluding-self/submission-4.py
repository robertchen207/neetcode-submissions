import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = {}
        tag_value = 1
        left_product = 1
        right_product = 1
        answer = []
        for i in range(len(nums)):
            if i != 0:
                left_product *= nums[i-1]
            answer.append(left_product)
            
        for i in range(len(nums)-1,-1,-1):
            if i != len(nums)-1:
                right_product *= nums[i+1] 
            answer[i] *= right_product

        return answer