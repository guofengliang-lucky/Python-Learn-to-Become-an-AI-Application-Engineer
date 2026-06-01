#字典
# #基本格式：字典名 = {键1:值1,键2:值2,键3:值3}
# dic = {'小明':16,'小红':18}
# print(type(dic))
# print(dic)
# # 字典中的键具有唯一性，值可以重复
# dic = {'小红':16,'小红':18} # 不会报错，后面的会把前面的覆盖掉
# print(dic)

#字典常见操作一
#查看元素 ： 变量名[键名]、变量名.get(键名)

# dic = {'小明':16,'小红':18}
# # print(dic[2]) # 错误：不可以根据下标查询，字典中没有下标，找元素需要根据键名查找。
# print(dic['小红'])
# # print(dic['小鼻嘎']) # 键名不存在时会报错
# print(dic.get('小明'))

#添加元素
# 变量名[键名]=值
# 注意：键名存在时就更新，键名没有时就新增。
# dic = {'小明':16,'小红':18}
# dic['小雨'] =20
# print(dic)
# dic['小雨'] =22
# print(dic)

#删除元素
# dic = {'小明':16,'小红':18}
# # del dic # 删除所有，连字典变量也删除了
# # print(dic) # 已删除，直接报错
# # del dic['小明']
# # print(dic)
# dic.pop('小明')
# dic.pop('qqq') # 没有键时会报错
# print(dic)


#字典常见操作二
dic = {'小明':16,'小红':18}
#1、len()方法
print(len(dic))
#2 keys() 返回字典里包含的所有键名
print(dic.keys())
for i in dic:
 print(i)
#3、values():返回字典里包含的所有值
print(dic.values())

for i in dic.values():
    print(i)

#4、返回字典里包含的所有键值对
print(dic.items())
for i in dic.items():
    print(i)