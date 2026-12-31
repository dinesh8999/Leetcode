class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        sum = 0
        count = 0
        target = k * threshold
        for i in range(k):
            sum += arr[i]
        if sum >= target:
            count += 1
        for i in range(k, len(arr)):
            sum += arr[i]
            sum -= arr[i-k]
            if sum >= target:
                count += 1
        return count
        