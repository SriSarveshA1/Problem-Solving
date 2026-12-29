class Solution:
    def lengthOfLIS(self, arr: list[int]) -> int:
        n = len(arr)

        dp = [1 for i in range(n)]

        max_dp = 1
        for i in range(1,n):

            max_ele = -1
            for j in range(i-1,-1,-1):
                if arr[j] < arr[i]:
                    max_ele = max(max_ele,dp[j])
                
            
            if max_ele != -1:
                # There exists a number which is before current i , which is lesser than current arr[i]
                # so we can extend the subsequence from it
                dp[i] = max_ele + 1
            
            
            max_dp = max(dp[i],max_dp)
        
        return max_dp