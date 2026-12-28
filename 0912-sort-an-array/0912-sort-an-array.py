
class Solution:
    def sortArray(self, nums):
        n = len(nums)
        temp = [0] * n

        size = 1

        while size < n:
            for start in range(0, n, 2 * size):

                mid = min(start + size, n)
                end = min(start + 2 * size, n)

                i = start
                j = mid
                k = start

                # Merge two sorted parts
                while i < mid and j < end:
                    if nums[i] <= nums[j]:
                        temp[k] = nums[i]
                        i += 1
                    else:
                        temp[k] = nums[j]
                        j += 1
                    k += 1

                # Copy remaining left elements
                while i < mid:
                    temp[k] = nums[i]
                    i += 1
                    k += 1

                # Copy remaining right elements
                while j < end:
                    temp[k] = nums[j]
                    j += 1
                    k += 1

            nums, temp = temp, nums
            size *= 2

        return nums
