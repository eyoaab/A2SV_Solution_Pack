class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        counts = Counter(nums)
        u = sorted(counts.keys())
        ans = []

        while len(ans)<len(nums):
            for x in u:
                if counts[x]>0:
                    ans.append(x)
                    counts[x] -= 1
                    
        return ans