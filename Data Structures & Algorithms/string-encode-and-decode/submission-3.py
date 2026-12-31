class Solution:

    def encode(self, strs: List[str]) -> str:
        encoding = []
        for i in strs:
            encoding.extend(str(len(i)) + "#" + i)
        encoding = "".join(encoding)
        return encoding
    def decode(self, s: str) -> List[str]:
        decoding = []
        encoding = s
        while encoding:
            decode_hash = encoding.find("#")
            decode_index = encoding[:int(decode_hash)]
            encoding = encoding[int(decode_hash) + 1:]
            decoded_string = encoding[:int(decode_index)]
            decoding.append(decoded_string)
            encoding = encoding[int(decode_index):]
        return decoding
            