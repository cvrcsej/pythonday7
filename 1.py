# def first_num(i):
#     s = str(i)
#     s1 = s[0]
#     i1 = int(s1)
#     print(i1)

# i = int(input('Enter num: '))
# first_num(i)

def first_num(i):
    while i >=  10:
        i //= 10
    print(i)
i = int(input('Enter num: '))
first_num(i)