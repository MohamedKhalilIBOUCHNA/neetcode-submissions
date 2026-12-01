class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l = []
        first = 0 
        for i,n in enumerate(nums) : 
            if (target - n ) not in nums[i+1:] : 
                continue 
            l.append(i) 
            first = n 
            break
        for j in range (l[0] + 1 , len(nums)) : 
            if first + nums [j] == target : 
                l.append(j)
                break 
        return l 
