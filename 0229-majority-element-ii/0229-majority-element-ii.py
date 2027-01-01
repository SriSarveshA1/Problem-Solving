class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        
        n = len(nums)
        candidate1 = -10000000
        count1 = 0

        candidate2 = -10000000
        count2 = 0

        for num in nums:
            print('num = ',num)
            
            if count1 == 0 and not candidate2 == num:
                candidate1 = num 
                count1=1
                print("candidate1 =",candidate1,"count1 =",count1)
                print("candidate2= ",candidate2,"count2=",count2)
                continue
            if count2 == 0 and not candidate1 == num:
                candidate2 = num
                count2=1
                print("candidate1 =",candidate1,"count1 =",count1)
                print("candidate2= ",candidate2,"count2=",count2)
                continue 
            
            if num != candidate1 and num != candidate2:
                count1 -=1
                count2 -=1
                print("candidate1 =",candidate1,"count1 =",count1)
                print("candidate2= ",candidate2,"count2=",count2)
            elif num == candidate1:
                count1 +=1
                print("candidate1 =",candidate1,"count1 =",count1)
                print("candidate2= ",candidate2,"count2=",count2)
            elif num == candidate2:
                count2 +=1 
                print("candidate1 =",candidate1,"count1 =",count1)
                print("candidate2= ",candidate2,"count2=",count2)


        res = []
        tar_count1 = 0
        tar_count2 = 0
        for num in nums:
            if num == candidate1:
                tar_count1+=1
            elif num == candidate2:
                tar_count2+=1

        
        if tar_count1>int(n/3):
            res.append(candidate1)
        
        if tar_count2>int(n/3):
            res.append(candidate2)
            
        
        
        return res