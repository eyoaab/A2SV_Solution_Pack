# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left ,right,best = 1 ,n ,0

        while left <= right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid -1
                best = mid
            else:
                left = mid + 1

        return best