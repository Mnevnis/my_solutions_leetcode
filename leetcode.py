## 283 Move zeroes

nums = [1, 0]
lnght = len(nums)
l = r = 0

while True:
    if r == lnght - 1 or l == lnght - 1:
        break

    if nums[l] == 0:
        while r < lnght and nums[r] == 0:
            if r == lnght - 1 or l == lnght - 1:
                break
            r += 1
        nums[l] = nums[r]
        nums[r] = 0
        l += 1
    else:
        l += 1
        r += 1


print(nums)