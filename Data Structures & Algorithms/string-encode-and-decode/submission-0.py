class Solution:

    def encode(self, strs: List[str]) -> str:
        # pseudo code
        # encode_word = ""
        parts = []
        for s in strs:
            word_length = f'{len(s)}#'
            new_word = f'{word_length}{s}'
            # encode_word += new_word 
            parts.append(new_word)

        return "".join(parts)



    def decode(self, s: str) -> List[str]:
        ## 5#Hello5#World
        ## Two Pointer 
        res = []
        i = 0
        while i < len(s):
            idx_code = s.find('#', i)
            num = s[i:idx_code]
            sentence = s[idx_code+1:idx_code + 1 + int(num)]
            res.append(sentence)
            i = idx_code + len(sentence) + 1

        return res

            



