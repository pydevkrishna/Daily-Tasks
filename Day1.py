#Dp Basics and Fibbonaci Series

#Question 1:
def climbingStairs(n):
    if n==1 or n==2:
        return n
    return climbingStairs(n-1)+climbingStairs(n-2)
print(climbingStairs(5))

#Question 2:
def minCostClimbingStairs(cost):
    if len(cost)==1:
        return cost[0]
    if len(cost)==2:
        return min(cost[0],cost[1])
    return min(minCostClimbingStairs(cost[:-1]),minCostClimbingStairs(cost[:-2]))
minCost=minCostClimbingStairs([10,15,20])
print(minCost)

#Question 3:
def houseRobber(nums):
    if len(nums)==1:
        return nums[0]
    if len(nums)==2:
        return max(nums[0],nums[1])
    return max(houseRobber(nums[:-1]),houseRobber(nums[:-2])+nums[-1])
print(houseRobber([1,2,3,1]))

#Question 4:
def maxSubArray(nums):
    if len(nums)==1:
        return nums[0]
    if len(nums)==2:
        return max(nums[0],nums[1])
    return max(maxSubArray(nums[:-1]),maxSubArray(nums[:-2])+nums[-1])
print(maxSubArray([1,2,3,1]))

#Question 5:
def longestIncreasingSubsequence(nums):
    if len(nums)==1:
        return nums[0]
    if len(nums)==2:
        return max(nums[0],nums[1])
    return max(longestIncreasingSubsequence(nums[:-1]),longestIncreasingSubsequence(nums[:-2])+nums[-1])
print(longestIncreasingSubsequence([1,2,3,1]))