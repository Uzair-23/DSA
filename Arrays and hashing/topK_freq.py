class Solution:
    def topKFrequent(self, nums, k):
        # Step 1: Count frequency of each number
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        # Step 2: Create buckets
        buckets = [[] for _ in range(len(nums) + 1)]

        # Step 3: Place each number in its frequency bucket
        for num, freq in count.items():
            buckets[freq].append(num)

        # Step 4: Traverse buckets from highest frequency
        result = []

        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)

                if len(result) == k:
                    return result