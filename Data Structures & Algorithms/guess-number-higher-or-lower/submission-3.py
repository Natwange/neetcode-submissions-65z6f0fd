# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        '''
        U: guess a number from 1 to n, and use guess(int num) to determine if
        the guess is right
            I: int
            O: int

        M: Binary Search
            search space = 1 to n, n = 3, search space = [1,2,3]
            target is in guess function
        '''
        l, r = 1, n

        while l <= r:
            mid = (l + r) // 2
            guess_res = guess(mid)

            if guess_res == 0:
                return mid

            elif guess_res == -1:
                r = mid - 1

            else:
                l = mid + 1
        return 1

    
