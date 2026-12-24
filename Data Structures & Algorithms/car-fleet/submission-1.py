class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleet = 0
        fleetTime = 0

        for p, s in cars:
            time = (target - p) / s

            if time > fleetTime:
                fleet += 1
                fleetTime = time

        return fleet