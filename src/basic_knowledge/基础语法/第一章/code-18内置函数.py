"""
内置函数
"""
#1、查看所有的内置函数
# 大写字母开头，一般都是内置常量名，小写字母开头的一般都是内置函数名
# import builtins
# print(dir(builtins))
# print(abs(-1)) # 绝对值
# print(sum([1,2,3,4,5]))
# print(len([1,2,3,4,5]))

#2、min() 求最小值
# print(min(1,2,3,4,5))
# print(min(1,2,3,4,-5, key = abs))
#3、max() 求最大值
# print(max(1,2,3,4,5))

#4、zip():将可迭代对象作为参数，将对象中对应的元素打包成一个个元组
# li = [1,2,3,4]
# li2 = ['a','b','c']
# print(zip(li,li2))
# for i in zip(li,li2):
#     print(i)
#     print(type(i))
#
# #转换成列表打印
# print(list(zip(li,li2)))

#5、map()：
li = [1,2,3,4]
def funa(a):
    return a * 5
mp = map(funa,li)
print(mp)
#第一种方式：for循环取出
for i in mp:
    print(i)
# 转换成列表打印
print(list(mp))





