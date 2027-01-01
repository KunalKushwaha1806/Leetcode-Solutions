# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:



#         int firstBadVersion(int n) {
#     int left =1;
#     int right =n;
#     int mid=0;
#     while(left<right){
#         mid=left+(right-left)/2;
#         if(isBadVersion(mid)){
#             right=mid;
#         }else{
#             left=mid+1;
#         }
#     }
#     return left;
# }
        
        left=1
        right=n
        mid=0
        while left<right:
            mid=left+(right-left)/2
            if isBadVersion(mid):
                right=mid
            else:
                left=mid+1
        return int(left)