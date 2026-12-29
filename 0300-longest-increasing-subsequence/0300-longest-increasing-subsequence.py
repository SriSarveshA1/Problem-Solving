class Solution:
    def return_first_ele_greator_or_equal(self,arr,target):
        n = len(arr)

        l = 0
        r = n-1

        ans = -1
        while l<=r:
            mid = int(l+(r-l)/2)

            if target > arr[mid]:
                l = mid+1
            elif target <= arr[mid]:
                ans = mid
                r = mid-1
        
        return ans


    def lengthOfLIS(self, arr: list[int]) -> int:

        tails = []

        for ele in arr:
            n = len(tails)

            if len(tails) == 0:
                tails.append(ele)
                continue
            
            if tails[n-1] < ele:
                tails.append(ele)
                continue
            
            # Find the index in which we can replace the ele and that index(length=index+1) for that particular
            # length that ele will be the best end

            idx = self.return_first_ele_greator_or_equal(tails,ele)
            tails[idx] = ele
        
        return len(tails)