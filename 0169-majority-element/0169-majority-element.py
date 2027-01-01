class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        target = -1

        for num in nums:
            if count == 0:
                target = num
                count = 1
            else:
                # check if the new num is same as target 
                # if yes increase the count
                if num == target:
                    count+=1
                else: # reduce the count
                    count-=1
        
        return target