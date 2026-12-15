class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)

        map = defaultdict(int)

        start = 0
        end = 0
        m = 1

        while end < len(s):
            
            if map[s[end]] >= 1:
                map[s[start]] -= 1
                start += 1
                continue
            

            m = max(m, end - start + 1)

            map[s[end]] += 1
            end += 1 

        
        return m



