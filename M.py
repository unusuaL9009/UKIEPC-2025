n = int(input())
stops = [int (x) for x in input().split(" ")]
minIndex = 0
minLen = 9999999999

for i in range(n):
    if (i+2 < n):
        if stops[i+2] - stops[i] < minLen:
            minLen = stops[i+2] - stops[i]
            minIndex = i + 1

stops.pop(minIndex)

maxLen = 0
for i in range(len(stops) - 1):
    maxLen = max(maxLen, stops[i+1] - stops[i])

print(maxLen)