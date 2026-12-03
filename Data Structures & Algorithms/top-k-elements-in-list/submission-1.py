import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #initialize
        counter = Counter(nums)
        n = len(nums)
        buckets = [0] * (n + 1)

        #create buckets and drop nums
        for num, freq in counter.items():
            if buckets[freq] == 0:
                buckets[freq] = [num]
            elif buckets[freq] != 0:
                buckets[freq].append(num)

        #crawl back and count
        ret = []
        for i in range (n, -1, -1):
            if buckets[i] != 0:
                ret.extend(buckets[i])
            if len(ret) == k:
                break
        
        return ret


