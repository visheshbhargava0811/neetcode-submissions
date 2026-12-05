class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = zip(position , speed)
        cars = sorted(cars , key = lambda x:x[0] , reverse = True)

        fleets = 0
        time = 0

        for pos , s in cars:
            t = (target - pos) / s
            if t > time:
                fleets +=1
                time = t
        return fleets
        