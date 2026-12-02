def findMirrorException(self, nums: list[int]) -> int:
    a = list(set(nums))
    for i in a:
        b = int(str(i)[::-1])
        if b not in nums:
            return i
    return -1     