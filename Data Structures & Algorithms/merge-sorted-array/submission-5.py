class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = m-1 #left array pointer
        j = n-1 #right array pointer
        right = m+n-1 #swap position

        while j >= 0:
            if nums2[j] <= nums1[i] and i >= 0:
                nums1[right] = nums1[i]
                i -=1
            else:
                nums1[right] = nums2[j]
                j -= 1
            right -= 1
        
