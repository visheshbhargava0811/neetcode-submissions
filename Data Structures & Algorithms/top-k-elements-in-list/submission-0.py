import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # bucket sort approach
        count = {}
        for num in nums:
            count[num] = count.get(num , 0) + 1
        
        res = [[] for i in range(len(nums) + 1)] 

        for num , val in count.items():
            res[val].append(num)
        
        ans = []
        
        for i in range(len(res) - 1 , -1 , -1):
            if len(ans) < k:
                for j in res[i]:
                    ans.append(j)
        
        return ans




        # heap approach
        '''

        count = {}
        for num in nums:
            count[num] = count.get(num , 0) + 1
        
        heap = []
        
        for i , val in count.items():
            heapq.heappush(heap , ( - val , i))
        
        ans = []

        while len(ans) < k:
            val , i = heapq.heappop(heap)
            ans.append(i)
        
        return ans
        '''
        


        
        # hashmap approach O(nlogn time) 
        '''
        count = {}
        for num in nums:
            count[num] = count.get(num , 0) + 1
        
        res = []
        
        for i , val in count.items():
            res.append((val , i))
        
        res.sort(reverse = True)

        ans = []

        for val , i in res:
            if len(ans) < k:
                ans.append(i)
        
        return ans
        '''

        

        