#1、定义：是处理一组有序项目的数据结构
# 基本格式
# 列表名 = [元素1,元素2,元素3,元素4]
#注意：
# 所有元素放在[]，元素与元素之间用,隔开
#元素之间的类型可以各不相同
# li = [1,2,'a',4,5]
# print(li,type(li))
# print(li[1:3])
#列表是可迭代对象，可以for循环遍历取值
# for i in li:
#     print(i)

# 列表的常见操作
#①、添加元素: append(),extend(),insert()
# li = ['one','two','three','four']
# li.append('five') # append 整体添加
# li.append('five')
# print(li)
#结果：['one', 'two', 'three', 'four', 'five', 'five']

# li.extend('four') # 分散添加，将另外一个类型中的元素逐一添加
# print(li)
#结果： ['one', 'two', 'three', 'four', 'five', 'five', 'f', 'o', 'u', 'r']

# li.insert(3,'our') # 要添加指定位置
# print(li)
#结果：['one', 'two', 'three', 'our', 'four', 'five', 'five', 'f', 'o', 'u', 'r']

#修改元素
#直接通过下标就可以进行修改
# li[1] = 'a'
# print(li)

#查找元素
# in: 存在返回True,不存在返回False
# print('a' in li)
# # not in: 不存在返回True,存在返回False
# for i in li:
#     if i == 'three':
#         print(i)
#     else:
#         print(f"{i}不在{li}列表中")

# index: 跟字符串的用法一样，返回指定数据所在位置的下标，如果查找的数据不存在就报错；
# count: 统计指定数据在当前列表出现的次数

#删除元素
#del
# li = ['one','two','three','four']
# # del li
# # print(li) 列表已经删除，打印报错
# li.pop() # 默认删除最后一个元素
# li.pop(1) # 删除指定位置的元素
# print(li)

#remove: 根据元素的值进行删除
# li = ['one','two','three','four']
# # li.remove(1)  # 删除元素
# li.remove("one")
# print(li)

# 排序
#sort: 将列表按照指定的顺序重新排序，默认从小到大
# li = ['one','two','three','four']
# li.sort()
# print(li)
# li = [3,1,4,2]
# # li.sort()
# li.reverse() # 反转，不能理解为倒序
# print(li)

#列表推导式
#格式一：[表达式 for 变量 in 列表]
# li = ['one','two','three','four']
# [print(i) for i in li]

# li = []
# for i in range(1,6):
#     li.append(i)
# print(li)

# [li.append(i) for i in range(1, 10)]
# print(li)

#格式二：[表达式 for 变量 in 列表 if 条件]
#把奇数放进列表
# li = []
# [li.append(i) for i in range(1,100) if i % 2 ==1]
# print(li)

# 列表嵌套
# 含义：一个列表中又有一个列表
li = [1,2,[4,5,6],6,7]
print(li[2][1]) # 取出内层列表中的指定元素
