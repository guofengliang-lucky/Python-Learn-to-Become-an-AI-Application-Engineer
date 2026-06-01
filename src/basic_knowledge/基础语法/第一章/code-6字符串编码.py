# 1、字符串编码
# 本质上就是二进制数据与自然语言文字的意义对应关系
# 1.2、Unicode:所有字符都是两个字节。
# 好处：字符与数据之间的转换速度更快些
#坏处：占用空间大

# 1.3 UTF-8:精准，对不同的字符用不同的长度表示
# 优点：节省空间
#缺点: 字符与数据的转换速度慢，每次需要计算字符需要多少个字节来表示
# 1.4 字符串编码转换
# a = "hello"
# print(a,type(a))
# a1 = a.encode() #编码
# print("编码后：",a1)
# print(type(a1))
# a2 = a1.decode()
# print(type(a2))
# 注意：对于bytes,只需要知道是它跟字符串类型之间的互相转换

str = "亮哥爱学习"
str1 = str.encode("utf-8")
print(str1)
str2 = str1.decode()
print(str2)