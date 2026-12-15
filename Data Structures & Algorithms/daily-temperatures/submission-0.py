class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        st = []

        i = 0

        while i < len(temperatures):
            if st and temperatures[st[-1]] < temperatures[i]:
                pos = st.pop()
                res[pos] = i - pos
                continue
            
            st.append(i)
            i +=1
        
        return res