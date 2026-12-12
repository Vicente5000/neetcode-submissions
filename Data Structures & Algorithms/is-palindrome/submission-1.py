import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = re.sub(r'[^A-Za-z0-9]', '', s.lower())
        for i in range((int)(len(cleaned)/2)):
            j = len(cleaned) -1 - i
            if (cleaned[i] != cleaned[j]):
                return False

        return True