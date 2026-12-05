class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string += str(len(s)) + '#' + s
        return encoded_string


    def decode(self, s: str) -> List[str]:
        decoded_string, left = [], 0
        while left < len(s):
            right = left
            while s[right] != '#':
                right += 1
            length = int(s[left:right])
            left = right + 1
            right = left + length
            decoded_string.append(s[left:right])
            left = right
        return decoded_string
