### 283 Move zeroes
from string import digits


# nums = [1, 0]
# lnght = len(nums)
# l = r = 0
#
# while True:
#     if r == lnght - 1 or l == lnght - 1:
#         break
#
#     if nums[l] == 0:
#         while r < lnght and nums[r] == 0:
#             if r == lnght - 1 or l == lnght - 1:
#                 break
#             r += 1
#         nums[l] = nums[r]
#         nums[r] = 0
#         l += 1
#     else:
#         l += 1
#         r += 1
#
#
# print(nums)

# ### 88 Merge Sorted Array
#
# nums1 = [0]
# m = 0
# nums2 = [1]
# n = 1
#
# p1 = m - 1
# p2 = n - 1
# p = m + n - 1
#
# while p1 >= 0 and p2 >= 0:
#     if nums1[p1] > nums2[p2]:
#         nums1[p] = nums1[p1]
#         p1 -= 1
#     else:
#         nums1[p] = nums2[p2]
#         p2 -= 1
#     p -= 1
#
# while p2 >= 0:
#     nums1[p] = nums2[p2]
#     p2 -= 1
#     p -= 1
#
#
# print(nums1)

# ### 7 Reverse Integer
#
# def N7_Reverse_Integer():
#     sign = (-1 if str(x)[0] == '-' else 1)
#     n = (str(x)[1:][::-1] if sign == -1 else str(x)[::-1])
#     stavn = '2147483647'
#
#     if len(n) < len(stavn):
#         return int(n) * sign
#     elif len(n) == len(stavn) and stavn > n:
#         return int(n) * sign
#     else:
#         return 0


# ### 3. Longest Substring Without Repeating Characters
#
# def N3_Longest_Substring(s):
#     l = lenght = best_lenght = 0
#     r = -1
#     elems = set()
#
#     while r < len(s) - 1:
#         r += 1
#         lenght += 1
#         right_letter = s[r]
#         if right_letter not in elems:
#             if lenght > best_lenght:
#                 best_lenght = lenght
#             elems.add(right_letter)
#         elif right_letter in elems:
#             left_letter = s[l]
#             while True:
#                 if left_letter != right_letter:
#                     elems.remove(left_letter)
#                     l += 1
#                     lenght -= 1
#                     left_letter = s[l]
#                 else:
#                     l += 1
#                     lenght -= 1
#                     break
#         if lenght > best_lenght:
#             best_lenght = lenght
#
#     return best_lenght
#
# s = "pwwkew"
# print(N3_Longest_Substring(s))

# ### 27. Remove Element
#
# def N27_Remove_Element(nums, val):
#     k = 0
#     for i in range(0, len(nums)):
#         if nums[i] != val:
#             nums[k] = nums[i]
#             k += 1
#     return k
#
#
# nums = [0, 1, 2, 2, 3, 0, 4, 2]
# val = 2
# print(N27_Remove_Element(nums, val))


# ### 9. Palindrome Number
#
# def N9_Palindrome_Number(x):
#     length = len(str(x))
#     xstr = str(x)
#     if length % 2 == 0:
#         for i in range(length // 2 + 1):
#             if xstr[i] != xstr[-i - 1]:
#                 return False
#         return True
#     else:
#         for i in range(length // 2):
#             if xstr[i] != xstr[-i - 1]:
#                 return False
#             return True
#
# print(N9_Palindrome_Number(10001))

# ### 66. Plus One
#
# def N66_Plus_One(digits) -> list:
#     for i in range(len(digits) - 1, -1, -1):
#         if (i == 0) and digits[i] + 1 == 10:
#             digits[i] = 0
#             digits[:] = [1] + digits
#             return digits
#         elif digits[i] + 1 == 10:
#             digits[i] = 0
#             continue
#         else:
#             digits[i] += 1
#             return digits
#     return digits
#
# digits = [1, 2, 3]
# print(N66_Plus_One(digits))

### 204. Count Primes

def N204_Count_Primes(n):
    def is_prime(n):
        for j in range(2, int(n ** 0.5) + 1):
            if n % j == 0 and n != j:
                return False
        return True

    c = 0
    for i in range(2, n):
        if is_prime(i):
            c += 1
    return c

n = 1
print(N204_Count_Primes(n))