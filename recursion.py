'''
recursion.py
Alexander Brown
HW 18 - Two Recursive Problems
12-6-23
'''

def count(L, key):
    '''FUnction works'''
    '''If list is empty, return 0'''
    if not L:
        return 0
    else:
        '''add 1 to count for each key in list and returning final result as intger'''
        return (L[0] == key) + count(L[1:], key)

def flatten(obj):
    '''Function Works'''
    '''If object is not in a list, make it one and return that'''
    if not isinstance(obj, list):
        return [obj]
    else:
        '''Remove nested lists and make a new single un-nested list'''
        return [object for inner_list in obj for object in flatten(inner_list)]