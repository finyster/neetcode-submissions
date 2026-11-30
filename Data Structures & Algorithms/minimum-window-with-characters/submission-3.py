class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = {}
        window = {}

        for char in t:
            target[char] = target.get(char, 0) + 1

        have = 0
        need = len(target)

        left = 0
        min_length = float("inf")
        start = 0

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1

            if char in target and window[char] == target[char]:
                have += 1

            while have == need:

                if right - left + 1 < min_length:
                    min_length = right - left + 1
                    start = left
                
                window[s[left]] -= 1

                if s[left] in target and window[s[left]] < target[s[left]]:
                    have -= 1
                
                left += 1

        if min_length == float("inf"):
            return ""
        
        return s[start:start + min_length]

            