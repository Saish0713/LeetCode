class Solution(object):
    def largestAltitude(self, gain):
        altitudes = [0]

        for i in range(len(gain)):
            altitudes.append(altitudes[i]+gain[i])

        return (max(altitudes))