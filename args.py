def func(a,b=10,*args,**kargs):
    print(a,b,args,kargs)


func(5)
func(5, 20)
func(5, 20, 30, 40)
func(5, x=100, y=200)
func(5, 20, 30, 40, x=100, y=200)
func(5, b=99)
lst = [30, 40]
dct = {'x': 1, 'y': 2}
func(5, 20, *lst, **dct)
