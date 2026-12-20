class Solution(object):
    def mergeAlternately(self, word1, word2):
        i = j = 0
        result =[]
        while(i<len(word1) and j<len(word2)):
            result.append(word1[i])
            result.append(word2[j])
            i+=1
            j+=1

        if len(word1) > len(word2):
            result.append(word1[i:])
        if len(word2) > len(word1):
            result.append(word2[j:])

        return ''.join(result)