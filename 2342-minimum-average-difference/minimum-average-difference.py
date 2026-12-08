class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        
        right_sum = sum(nums)
        N = len(nums)
        left_sum = 0
        ans = []

        for right in range(N - 1):
            right_sum -= nums[right]
            left_sum += nums[right]

            leftAvg = int(left_sum / (right + 1))
            rightAvg = int(right_sum / (N - right - 1))

            ans.append(abs(leftAvg - rightAvg))
        ans.append(int(sum(nums) / N))    
        print(ans)
        return ans.index(min(ans))  if ans else 0  