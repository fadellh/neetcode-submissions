class Solution:
    def rob(self, nums: List[int]) -> int:
        mem = [0] * (len(nums)+1)
        maximum = 0
        if len(nums) == 1:
            maximum = nums[0]
        if len(nums) > 1:
            mem[0] = nums[0]
            mem[1] = max(mem[0], nums[1])
            maximum = max(mem[0], mem[1])

        for i in range(2, len(nums)):
            mem[i] = max(mem[i-2] + nums[i], mem[i-1]) 

            if mem[i] > maximum:
                maximum = mem[i]

        return maximum
        