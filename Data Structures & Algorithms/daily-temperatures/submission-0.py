class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stk = []
        result = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            while stk and stk[-1][0] < temp:
                stk_temp, stk_i = stk.pop()
                result[stk_i] = i - stk_i
            
            stk.append((temp, i))

        return result
            