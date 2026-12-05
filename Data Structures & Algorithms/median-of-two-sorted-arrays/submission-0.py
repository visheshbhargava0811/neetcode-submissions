class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1 , nums2 = nums2 , nums1

        L = 0
        R = len(nums1) - 1

        halve = (len(nums1) + len(nums2)) // 2 # we want to find the middle point of this combined list

        while True:
            mid = (L + R) // 2
            other_mid = halve - mid - 2 # reason behind this -2 is we start our idx from 0 so 1 comes from the mid we are subtracting other from the other_mid idx we want

            nums1Left = nums1[mid] if mid >= 0 else float('-inf')
            nums2Left = nums2[other_mid] if other_mid >= 0 else float('-inf')
            nums1Right = nums1[mid + 1] if mid + 1 < len(nums1) else float('inf')
            nums2Right = nums2[other_mid + 1] if other_mid + 1 < len(nums2) else float('inf')

            if nums1Left <= nums2Right and nums2Left <= nums1Right:
                if (len(nums1) + len(nums2)) % 2 == 0:
                    return (max(nums1Left , nums2Left) + min(nums1Right , nums2Right)) / 2
                else:
                    return min(nums2Right , nums1Right)
            
            elif nums1Left > nums2Right:
                R = mid - 1
            
            elif nums2Left > nums1Right:
                L = mid + 1

        