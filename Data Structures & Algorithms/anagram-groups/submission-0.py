class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_a = {}
        for i in strs:
            if ("".join(sorted(i))) in dict_a:
                dict_a[("".join(sorted(i)))].append(i)
            else:
                dict_a[("".join(sorted(i)))] = [i]
        answers = []
        for key, value in dict_a.items():
            answers.append(dict_a.get(key))
        return answers
            