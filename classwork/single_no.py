
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res = 0
        for i in nums:
            res = res ^ i
        return res


# Main program
nums = list(map(int, input("Enter numbers: ").split()))

obj = Solution()

result = obj.singleNumber(nums)

print("Single number:", result)
