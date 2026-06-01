"""
1、作用域：指的是变量生效的范围，分为两种：全局变量、局部变量
"""
# a = 100
# def score(a):
#     print(a)
# score(100)

"""
global:申明成全局变量
"""
# def study():
#     global a
#     a = "好好学习，天天向上"
#     print(a)
# study()
# print(a)

"""
nonlocal:申明成非局部变量
了解即可
"""

"""
匿名函数
函数 = lambda 形参: 返回值(表达式)
调用：结果 = 函数名(实参)
"""
#普通函数
def add(a,b):
    return a+b
print(add(1,2))

#匿名函数
add = lambda a,b: a+b
print(add(1,2))

#lambda的函数形式：
#1、无无参数
add = lambda: 1+2
print(add())
#2、一个参数
add = lambda a: a+2
print(add(1))
#3、多个参数
add = lambda a,b: a+b
print(add(1,2))
#4、默认参数
add = lambda a,b=2: a+b
print(add(1))

#5、lambda结合if判断
add = lambda a,b: a+b if a>b else a-b
print(add(1,2))