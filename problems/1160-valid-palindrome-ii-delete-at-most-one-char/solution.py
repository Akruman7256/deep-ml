def valid_palindrome(s):
    # s: a string of lowercase letters
    # return True or False

    left = 0
    right = len(s)-1
    length = len(s) 

    while left<right:
        if(s[left] == s[right]):
            left+=1
            right-=1
        else:
            left_1 = s[left+1:right+1]
            right_1 = s[left:right]
            return left_1 == left_1[::-1] or right_1 == right_1[::-1]
    return True
