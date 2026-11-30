class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mpp = {}

        for idx, item in enumerate(nums):
            required = target - item

            if required in mpp:
                return [mpp[required], idx]

            mpp[item] = idx