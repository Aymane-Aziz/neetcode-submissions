class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        cars = sorted(cars , reverse = True)
        fleet = 1
        ArrivalTime = []
        for p, s in cars:
            time = (target - p) / s
            ArrivalTime.append(time)
        fleetTime = ArrivalTime[0]
        for i in range(1,len(ArrivalTime)):
            if ArrivalTime[i] > fleetTime:
                fleet +=1
                fleetTime = ArrivalTime[i]
        return fleet

