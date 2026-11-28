class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for word in strs:
            result += str(len(word)) + '#' + word

        return result


    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            delimiter = s.find('#', i)

            length = int(s[i:delimiter])

            start = delimiter + 1
            end = start + length
            result.append(s[start:end])

            i = end

        return result