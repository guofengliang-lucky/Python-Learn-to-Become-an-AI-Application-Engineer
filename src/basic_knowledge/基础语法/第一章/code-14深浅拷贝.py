# 1.深浅拷贝
# 赋值
import copy

li = [1, 2, 3, 4, 5]
print(li, id(li[0]))
li1 = li  # 将li赋值给li1
print(li1, id(li1[0])) # l1 和 l2 的元素指向同一个对象，内存地址相同
li2 = li1.copy()
print(li2, id(li2[0]))
#浅拷贝：创建新的对象，但是对象内部元素还是指向原对象元素的内存地址

#深拷贝：数据完全不共享，外层的对象和内层的元素都拷贝了一遍，外层的内存地址不一样，内层的内存地址也不一样
li2.append(6)
li3 = copy.deepcopy(li2)
print(li3, id(li3[0]))