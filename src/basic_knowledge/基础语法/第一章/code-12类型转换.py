# 1、类型转换
# 1.1 int() :转换成一个整数，只能转换由纯数字组成的字符串
# float -> int
# a =1.2
# print(type(a))
# b = int(a)
# print(type(b))
# print(b)
# 浮点型强转为整型会去掉小数点及后面的数，只保留整数部分

# str -> int
# a = int('123')
# print(a,type(a))

# print(int('10-2')) # 错误：转换的字符串中包含非数字的字符

# 1.2 float() :转换成一个浮点数
# print(float(100))
# print(float('-1.2'))

# 1.3 str() :转换成一个字符串,任何类型都可以转换成字符串
# li = [1,2,3,4]
# str = str(li)
# print(str, type(str))

# 1.4 eval() :转换成一个对象
# print(eval('[1,2,3,4]'), type(eval('[1,2,3,4]')))
# print(eval('1+2'), type(eval('1+2'))) # 执行运算，并返回运算结果
# eval () 可以实现list、dict、tuple、str的转换
# st1 = "[[1,2,3,4],[8,1,3]]"
# print(st1, type(st1))
# li = eval(st1)
# print(li, type(li))

# str -> dict
# st2 = "{'name':'张三','age':18}"
# print(st2, type(st2))
# dic = eval(st2)
# print(dic, type(dic))
# eval () 非常强大，但是不够安全，容易被恶意修改数据，不建议使用

# 1.5 list() :将可迭代对象转换为列表
# print(list('abc'))
# print(list(range(1,10)))
# print(list(12345)) # 报错：不是可迭代对象
# dict ->  list
# print(list({'name':'张三','age':18})) # 字典转换为列表会去键名作为列表的值
# set -> list
print(list({1,2,3,4}))
print(list({'a','b','c','a'})) # 集合转换成列表会先去重



