"""
编写一个打招呼的函数，并调用它
"""
# def say_hello():
#     print("hello")
# say_hello()

#函数返回值
#1、一个返回值都没有。返回的是None
#2、一个返回值，就直接把返回值给调用者
#3、多个返回值，返回一个元组给调用者
# def add(a,b):
#     return a+b
# result = add(1,2),2
# print(result)

#函数的参数
#1、必备参数(位置参数)
#含义：传递和定义参数的顺序和个数必须一致
#格式：def 函数名(参数1,参数2,参数3)
# def add(a,b,c,d):
#     print(a+b+c+d)
# add() #没有传递参数，报错
# 2、默认参数
# 含义：传递参数时可以不传递该参数，
# 如果传递了该参数，则使用传递的参数，没有传递则使用默认参数
# def funb(b = 2):
#     print(b)
# funb()
# funb(200)

"""
1、必备参数：
2、默认参数
3、可变参数
4、关键参数
"""
def fun(a,b,*args,**kwargs):
    print(a,b)
    print(args)
    print(kwargs)

fun(1,2)

