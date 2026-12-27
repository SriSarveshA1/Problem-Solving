class Solution:
    def findMin(self, arr: list[int]) -> int:
        n = len(arr)
        l = 0
        r = n-1

        if n==1:
            return arr[0]

        while (l<=r):
            mid = int(l+((r-l)/2))

            if (
                (mid==0 and arr[mid]<arr[mid+1])
                or
                (mid==n-1 and arr[mid-1]>arr[mid])
                or
                (arr[mid-1]>arr[mid] and arr[mid]<arr[mid+1])    
                ):
                return arr[mid]

            if (arr[l]<arr[mid] and arr[mid]>arr[r]) or (l==mid and l!=r and arr[mid]>arr[r]):
                l = mid+1
            else:
                r = mid-1
        
        return -1
            