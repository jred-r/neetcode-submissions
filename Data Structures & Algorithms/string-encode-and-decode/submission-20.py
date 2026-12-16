class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for text in strs:
            encoded += f"{len(text)}#{text}"
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded: List[str] = []
        delimiter, start = 0, 0
        n = len(s)
        while start < n:
            while s[delimiter] != "#":
                delimiter += 1

            d_len = int(s[start:delimiter])
            start = delimiter + 1
            end = start + d_len
            decoded.append(s[start:end])
            start = delimiter = end

        return decoded
