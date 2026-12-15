class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        tuples = sorted([p, s] for p, s in zip(position, speed))[::-1]
        steps = [(target - p) / s for p, s in tuples]

        fleets = 0
        last_num = 0
        for i in range(len(steps)):
            if steps[i] > last_num:
                last_num = steps[i]
                fleets += 1
        return fleets