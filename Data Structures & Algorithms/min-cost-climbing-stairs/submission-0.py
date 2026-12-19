class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        mem = [0] * (len(cost)+1)
        # mem[0] = cost[0]
        # mem[1] = cost[1]
        # mem[2] = min(mem[0] + cost[2], mem[1])

        for i in range(2, len(cost)+1):
            mem[i] = min(mem[i-2] + cost[i-2], mem[i-1] + cost[i-1])

        # print(mem)
        return mem[len(cost)]