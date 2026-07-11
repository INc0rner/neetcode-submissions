import bisect as bs
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        rev = []
        queue = []
        for i in range(len(nums) - k + 1):
            if i == 0:
                queue = sorted(nums[0:k].copy())
                rev.append(queue[-1])
            else:
                bs.insort(queue,nums[i+k-1])
                index = bs.bisect_left(queue,nums[i-1])
                if index < len(queue) and queue[index] == nums[i-1]:
                    del queue[index]
                rev.append(queue[-1])
        return rev

