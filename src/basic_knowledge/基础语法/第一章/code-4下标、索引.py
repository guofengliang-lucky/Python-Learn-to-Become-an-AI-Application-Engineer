# 1、下标，从0开始
# python中的下标从0开始
# 作用：通过下标能够快速找到对应的数据
# 格式：字符串名[下标值]
# name = "luck is me"
# print(name[4])
# # 取下标时不要越界：IndexError: string index out of range
# print(name[20])


# 2、截取
# 含义：指对操作的对象截取其中的一部分
# str = "123456789"
# print(str[4:10])
# print(str[4:7])
# # 正数表示从左往右取值，负数表示从右往左取值
# print(str[-1:])
# print(str[:-1])
# print(str[:])
# print(str[-1::-5])

# 3、查找
# find (子字符串，开始位子下标，结束位置下标)
# str = "123456789"
# print(str.find("67"))
# print(str.find("67",3))
# print(str.find("67",1,3))

# index()
# str = "亮哥爱学习"
# print(str.index("亮"))
# print(str.index("习",2,3))

# 总结：find()与index()方法的区别：find没有找到返回-1，index没找到报错

# count(),返回某个子字符在整个字符串中出现的次数，没有的返回0.
# count(,子字符串，开始位置下标，结束位置下标)
# 注意，开始和结束下标可以省略，表示在整个字符串中查找
# name = "亮哥爱学习"
# print(name.count("哥"))
# print(name.count("哥",4))

# 4、判断
# 3.1 startswith():
# str = "qwerty"
# print(str.startswith("q"))
# print(str.startswith("q",3,6))

# 3.2 endswith()
# print(str.endswith("y",3,6))

# 3.3、isupper()
# str = "qwerty"
# print(str.isupper())
#
