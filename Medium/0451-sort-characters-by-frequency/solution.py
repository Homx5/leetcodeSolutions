from collections import Counter


class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        counts = Counter(s)
        buckets = [[] for _ in range(len(s) + 1)]

        for char, freq in counts.items():
            buckets[freq].append(char)

        result = []
        for freq in range(len(s), 0, -1):
            for char in buckets[freq]:
                result.append(char * freq)

        return "".join(result)
