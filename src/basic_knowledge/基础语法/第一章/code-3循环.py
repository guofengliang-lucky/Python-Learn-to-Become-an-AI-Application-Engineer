# 1、while 循环
i = 0
while i < 5:
    print("while 循环：", i)
    i += 1
print("while 循环结束")


# 2、while True 循环
import time
start_time = time.time()
while True:
    print("永远18岁！")
    # 5秒后停止循环
    if time.time() - start_time >= 5:
        break


# # 3 while 循环应用:计算1+2=3+4+.....100的和
sum = 0
i = 1
while i <= 100:
    sum += i
    i += 1
print("1+2+...+100=", sum)


# # 4 while循环嵌套
i = 0
while i < 5:
    j = 0
    while j < 5:
        print("i=", i, "j=", j)
        j += 1
    i += 1
print(f"while 循环结束: {i}, {j}")


# 5 for 循环
# 基本格式
# for 临时变量 in 可迭代对象：
# 循环体
# 注意冒号和缩进
str = "hello world"
for i in str:
    print(i)

# 6 range() 用来记录循环次数，相当于一个计数器
for i in range(5):
    print(i)

# 作业：用for循环计算1+2+3+4+5+....+100的值
sum = 0
for i in range(1, 101):
    sum += i
print("1+2+...+100=", sum)

# 7 break,continue关键字
# break: 跳出整个循环
i = 0
while i < 5:
    if i == 3:
        break
    print(i)
    i += 1

# continue: 跳过当前迭代,继续下一次循环
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue  # 跳过 i=3 的情况
    print(i)


