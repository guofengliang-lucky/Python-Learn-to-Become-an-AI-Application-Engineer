"""
【程序 1】
题目:有1、2、3、4个数字，能组成多少个互不相同且无重复数字的三位数?都是多少?1.程序分析:可填在百位、十位、个位的数字都是1、2、3、4。组成所有的排列后再去掉不满足条件的排列。
"""
import math
from functools import reduce

"""
程序源代码:
"""
# 方法1: 使用三层循环
count = 0  # 计数器
numbers = []  # 存储所有符合条件的三位数

for i in range(1, 5):  # 百位: 1-4
    for j in range(1, 5):  # 十位: 1-4
        for k in range(1, 5):  # 个位: 1-4
            # 确保三个位置的数字都不相同
            if i != j and i != k and j != k:
                num = i * 100 + j * 10 + k
                numbers.append(num)
                count += 1

print(f"能组成 {count} 个互不相同且无重复数字的三位数")
print("这些数是:")
for idx, num in enumerate(numbers, 1):
    print(num, end=" ")
    if idx % 6 == 0:  # 每行显示6个数
        print()
print()


"""
【程序 2】
题目:企业发放的奖金根据利润提成。
①、利润低于或等于10万元时，奖金可提 10%;
②、利润高于 10万元，低于20万元时，低于10万元的部分按10%提成，高于10万元的部分，可提成7.5%;
③、20万到40万之间时，高于20万元的部分，可提成5%;
④、40万到60万之间时高于40万元的部分,可提成3%;
⑤、60万到 100万之间时,高于60万元的部分,可提成 1.5%;
⑥、高于100万元时，超过 100万元的部分按1%提成;
从键盘输入当月利润1，求应发放奖金总数?
"""
# bonus = 0
# profit = float(input("请输入利润:"))
# if profit <= 100000:
#     bonus = profit * 0.1
# elif profit > 100000 and profit <= 200000:
#     bonus = 100000 * 0.1 + (profit - 100000) * 0.075
# elif profit > 20 and profit <= 40:
#     bonus =  100000 * 0.1 + 100000 * 0.075 + (profit - 200000) * 0.05
# elif profit > 40 and profit <= 60:
#     bonus =  100000 * 0.1 + 100000 * 0.075 + (profit - 200000) * 0.05 + (profit - 400000) * 0.03
# elif profit > 60 and profit <= 100:
#     bonus = 100000 * 0.1 + 100000 * 0.075 + (profit - 200000) * 0.05 + 200000 * 0.03 + (profit - 600000) * 0.015
# elif profit > 100:
#     bonus = 100000 * 0.1 + 100000 * 0.075 + (profit - 200000) * 0.05 + 200000 * 0.03 + (profit - 600000) * 0.015 + 400000 * 0.015 + (profit - 1000000) * 0.01
# print("奖金为:",bonus)


"""
【程序3】
题目:一个整数，它加上 100后是一个完全平方数，再加上268又是一个完全平方数，请问该数是多少?
"""
# def is_perfect_square(n):
#     if n < 0:
#         return False
#     root = int(math.sqrt(n))
#     return root * root == n
#
# # 正确的判断方式
# for x in range(-100, 1000000000000):  # 更大的搜索范围
#     if is_perfect_square(x + 100) and is_perfect_square(x + 368):
#         print(x)

"""
【程序 4】
题目:输入某年某月某日，判断这一天是这一年的第几天?
1.程序分析:以3月5日为例，应该先把前两个月的加起来，然后再加上5天即本年的第几天，特殊情况，闰年且输入月份大于3时需考虑多加一天
"""
# year = int(input('year:\n'))
# month = int(input('month:\n'))
# day = int(input('day:\n'))
# months=(0,31,59,90,120,151,181,212,243,273,304,334)
# if 0 <= month <=12:
#     sum=months[month-1]
# else:
#     print("输入错误")
# sum += day
# leap = 0
# if(year% 400 ==0) or (year%4 ==0 and year%100 !=0):
#     leap = 1
#     if(leap == 1) and (month > 2):
#         sum += 1
# print(year,"-",month,"-",day,"是",year,"年的第",sum,"天")

"""
【程序 5】
题目:输入三个整数xyz，请把这三个数由小到大输出。
1.程序分析:
我们想办法把最小的数放到x上，先将x与y进行比较，如果x>y则将x与y的值进行交换，
然后再用x与z进行比较，如果x>z则将x与z的值进行交换，这样能使x最小。
"""
# l = []
# for i in range(3):
#     x = int(input('请输入数字:\n'))
#     l.append(x)
#     l.sort()
# print(l)

"""
【程序 6】
题目:用*号输出字母C的图案。
1.程序分析:可先用'*号在纸上写出字母C，再分行输出。
"""
# print('Hello Python world!\n')
# print('       ' + '*'* 10)
# print('     ' + '*')
# print('   ' + '*')
# print('  ' + '*')
# print(' ' + '*')
# for i in range(3):
#  print('*')
# print(' ' + '*')
# print('  ' + '*')
# print('   ' + '*')
# print('     ' + '*')
# print('        ' + '*' * 10)

"""
【程序 7】
题目:输出特殊图案，请在c环境中运行，看一看，VeryBeautiful!
1.程序分析:字符共有256个。不同字符，图形不一样。
"""
# a=176
# b=219
# print(chr(b),chr(a),chr(a),chr(a),chr(b))
# print(chr(a),chr(b),chr(a),chr(b),chr(a))
# print(chr(a),chr(a),chr(b),chr(a),chr(a))
# print(chr(a),chr(b),chr(a),chr(b),chr(a))
# print(chr(b),chr(a),chr(a),chr(a),chr(b))

"""
【程序8】
题目:输出 9*9口诀。
1.程序分析:分行与列考虑，共9行9列，i控制行，j控制列。
"""
# for i in range(1,10):
#     for j in range(1,10):
#         result =i*j
#         print('%d * %d = % -3d' % (i,j,result))

# for i in range(1, 10):
#     for j in range(1, i + 1):
#         result = i * j
#         print(f'{j} * {i} = {result:2d}', end='  ')
#     print()  # 换行

"""
【程序 9】
题目:要求输出国际象棋棋盘。
1.程序分析:用i控制行,j来控制列,根据i+的和的变化来控制输出黑方格，还是白方格。
"""
import sys
# 输出国际象棋棋盘 - 使用特殊字符
# for i in range(8):
#     for j in range(8):
#         if (i + j) % 2 == 0:
#             print("■", end=" ")  # 黑色方格
#         else:
#             print("□", end=" ")  # 白色方格
#     print()  # 换行

"""
【程序 10】
题目:打印楼梯，同时在楼梯上方打印两个笑脸。
1.程序分析:用i控制行，i来控制列，i根据i的变化来控制输出黑方格的个数。
"""
# import sys
# sys.stdout.write(chr(1))
# sys.stdout.write(chr(1))
# print()
# for i in range(1,11):
#     for j in range(1,i + 1):
#         sys.stdout.write(chr(219))
#     print()

# 1. 增加字符重复次数
# 对于笑脸图案，可以重复输出更多字符
# for i in range(3):  # 增加行数
#     sys.stdout.write(chr(1) * 3)  # 每个字符重复3次
# print()

# 对于楼梯图案，增加每行的字符数量
# for i in range(1, 11):
#     for j in range(1, i + 1):
#         sys.stdout.write(chr(219) * 2)  # 每个方块字符重复2次
#     print()
# 2. 使用更大的字符或符号
# 使用更大的Unicode字符
# print("😀😀")  # 使用emoji笑脸
# # 或者使用多个字符组合成更大的图案
# print("███")  # 使用多个方块字符

# 3. 增加图案的尺寸参数
# 扩大楼梯尺寸
# scale = 2  # 缩放因子
# for i in range(1, 11):
#     for k in range(scale):  # 增加垂直方向的大小
#         for j in range(1, i + 1):
#             sys.stdout.write(chr(219) * scale)  # 增加水平方向的大小
#         print()

"""
【程序 11】
题目:
古典问题:
有一对兔子，从出生后第3个月起每个月都生一对兔子，小兔子长到第三个月后每个月又生一对兔子，假如兔子都不死，问每个月的兔子总数为多少?
1.程序分析: 兔子的规律为数列(125,5,8,13,21..
"""
# def rabbit_population(months):
#     if months <= 0:
#         return 0
#     elif months == 1 or months == 2:
#         return 2
#     else:
#         a,b = 1,1
#         for i in range(2,months+1):
#             current = a+b
#             a,b = b,current
#         return b
# # 输出前20个月的兔子数量：
# print("月份\t兔子对数")
# for i in range(1,21):
#     rabbits = rabbit_population(i)
#     print(f"{i}\t{rabbits}")

"""
【程序 12】
题目:判断101-200之间有多少个素数，并输出所有素数
1.程序分析:判断素数的方法:用一个数分别去除2到sqrt(这个数)，如果能被整除则表明此数不是素数，反之是素数。
"""
# h=0
# leap =1
# from math import sqrt
# from sys import stdout
# for m in range(101,201):
#     k =int(sqrt(m + 1))
#     for i in range(2,k + 1):
#         if m % i== 0:
#             leap=0
#             break
#     if leap == 1:
#        print( '%-4d' % m, end='')
#        if h % 10 == 0:
#         print()
#     leap=1
# print()  # 最后换行
# print('The total is %d' % h)  # 修正：正确语法

"""
【程序 13】
题目:打印出所有的“水仙花数”，所谓“水仙花数”是指一个三位数，其各位数字立方和等于该数
本身。
例如:153是一个“水仙花数”，因为153 = 1的三次方 + 5的三次方 + 3的三次方。
1.程序分析:利用for 循环控制 100-999个数，每个数分解出个位，十位，百位。
"""
# for n in range(1, 1000):
#     # 正确分解各位数字
#     i = n // 100  # 百位数字
#     j = (n // 10) % 10  # 十位数字
#     k = n % 10  # 个位数字
#     # 正确的水仙花数判断条件：各位数字的立方和等于原数
#     if n == i ** 3 + j ** 3 + k ** 3:
#         print("%-5d" % n)

"""
【程序 14】
题目:将一个正整数分解质因数。例如:输入90,打印出90=2*3*3*5
"""
# from sys import stdout
# n = int(input("input number:\n"))
# print("n =%d" % n)
# for i in range(2,n + 1):
#     while n != i:
#      if n % i== 0:
#          stdout.write(str(i))
#          stdout.write("*")
#          n = n / i
#      else:
#          break
# print("%d" % n)

"""
【程序 15】
题目:
利用条件运算符的嵌套来完成此题:
学习成绩>=90分的同学用A表示，
60-89分之间的用B表示，
60分以下的用C表示。
"""
# score = int(input("请输入你的成绩："))
# if score >= 90:
#     print("A")
# elif score >= 60:
#     print("B")
# else:
#     print("C")

"""
【程序 17】
题目:输入一行字符，分别统计出其中英文字母、空格、数字和其它字符的个数。
1.程序分析:利用 while 语句,条件为输入的字符不为"n'.
"""
# countalpha = 0
# countspace = 0
# countdigit = 0
# countother = 0
# words = input("请输入一行字符：")
# for i in words:
#     if i.isalpha():
#         countalpha += 1
#     elif i.isdigit():
#         countdigit += 1
#     elif i.isspace():
#         countspace += 1
#     else:
#         countother += 1
# print("英文字母:{} 空格:{} 数字:{} 其他字符:{}".format(countalpha, countspace, countdigit, countother))

"""
【程序 18】
题目:求 s=a+aa+aaa+aaaa+aa..a的值，其中a是一个数字。例如 2+22+222+2222+22222(此时共有5个数相加)，几个数相加有键盘控制。
1.程序分析:关键是计算出每一项的值。
"""
# 正确的实现方式
# Sn = 0
# n = int(input('n = :\n'))
# a = int(input('a = :\n'))
#
# # 方法1：使用字符串拼接
# total = 0
# current_term = ""
# for count in range(n):
#     current_term += str(a)
#     total += int(current_term)
# print(f"结果为: {total}")
#
# # 或者方法2：使用数学计算
# Sn = 0
# term = 0
# for count in range(n):
#     term = term * 10 + a
#     Sn += term
# print(f"结果为: {Sn}")

"""
【程序 19】
题目:一个数如果恰好等于它的因子之和，这个数就称为“完数”。
例如 6=1+2+3.编程找出 1000 以内的所有完数。
"""
"""
【程序 19】
题目:一个数如果恰好等于它的因子之和，这个数就称为"完数"。
例如 6=1+2+3.编程找出 1000 以内的所有完数。
"""
# from sys import stdout
# for j in range(2, 1001):
#     factors = []
#     factor_sum = 0
#     # 找出所有因子
#     for i in range(1, j):
#         if j % i == 0:
#             factors.append(i)
#             factor_sum += i
#     # 判断是否为完数
#     if factor_sum == j:
#         print(f"{j} =", end=" ")
#         # 输出所有因子
#         for i in range(len(factors)):
#             stdout.write(str(factors[i]))
#             if i < len(factors) - 1:
#                 stdout.write(' + ')
#         print(f" = {factor_sum}")

"""
【程序 20】
题目:一球从100米高度自由落下，每次落地后反跳回原高度的一半:再落下，求它在第10次落地时，共经过多少米?第10次反弹多高?
"""
# Sn =100.0
# Hn=Sn/2
# for n in range(2,11):
#     Sn += 2* Hn
#     Hn /= 2
# print('Total of road is %f' % Sn)
# print('The tenth is %f meter' % Hn)

"""
【程序 21】
题目:猴子吃桃问题:
猴子第一天摘下若干个桃子，当即吃了一半，还不瘾，又多吃了一个，第二天早上又将剩下的桃子吃掉一半，又多吃了一个。
以后每天早上都吃了前一天剩的一半零一个。
到第10 天早上想再吃时，见只剩下一个桃子了。
求第一天共摘了多少。
1.程序分析:采取逆向思维的方法，从后往前推断。
第八天：x - x/2 -1 =4
      x =10
第九天 x - x/2 -1 =1 
      x = 4
第十天：1      
"""
# x2=1
# # 具体解释：
# # 9 是起始值（包含）
# # 0 是结束值（不包含）
# # -1 是步长，表示每次减少1
# # 因此 range(9,0,-1) 会生成序列：9, 8, 7, 6, 5, 4, 3, 2, 1
# # 在猴子吃桃问题中，这个范围用于从第9天倒推到第1天，实现逆向计算。
# for day in range(9,0,-1):
#     x1=(x2+ 1)* 2
#     x2 =x1
# print(x1)


"""
【程序 22】
题目:两个乒乓球队进行比赛，各出三人。
甲队为a,b,c三人，乙队为x，y，z三人。已抽签决定比赛名单。
有人向队员打听比赛的名单。a说他不和x比，c说他不和x,z比，请编程序找出三队赛手的名单。
"""
# 甲队队员
# team_a = ['a', 'b', 'c']
# # 乙队队员
# team_b = ['x', 'y', 'z']
#
# # 使用暴力枚举法找出所有可能的对阵情况
# import itertools
#
# # 生成乙队的所有排列组合
# for perm in itertools.permutations(team_b):
#     # perm[0] 对应 a 的对手
#     # perm[1] 对应 b 的对手
#     # perm[2] 对应 c 的对手
#
#     # 检查约束条件
#     # a 不和 x 比
#     if perm[0] == 'x':
#         continue
#
#     # c 不和 x、z 比
#     if perm[2] == 'x' or perm[2] == 'z':
#         continue
#
#     # 如果满足所有条件，输出结果
#     print("比赛名单:")
#     print(f"a vs {perm[0]}")
#     print(f"b vs {perm[1]}")
#     print(f"c vs {perm[2]}")
#     break

"""
【程序 23】题目:打印出如下图案(菱形)
    *
   * * *
  * * * * 
 * * * * * 
* * * * * *
 * * * * * 
  * * * *
   * * *
    *      
"""
# from sys import stdout
# # 打印菱形的上半部分（包括中间最宽的一行）
# for i in range(5):
#     # 打印前导空格
#     for j in range(4 - i):
#         stdout.write(' ')
#     # 打印星号
#     for k in range(2 * i + 1):
#         stdout.write('*')
#     # 换行
#     print()
#
# # 打印菱形的下半部分
# for i in range(4):
#     # 打印前导空格
#     for j in range(i + 1):
#         stdout.write(' ')
#     # 打印星号
#     for k in range(7 - 2 * i):
#         stdout.write('*')
#     # 换行
#     print()

"""
【程序 24】
题目:有一分数序列:2/1，3/2，5/3，8/5，13/8，21/13..求出这个数列的前20项之和。
1.程序分析:请抓住分子与分母的变化规律。
"""
# 程序24：斐波那契分数序列前20项求和
# a, b = 2, 1  # 初始分子和分母
# sum_series = 0
#
# print("分数序列:")
# for i in range(20):
#     fraction = a / b
#     sum_series += fraction
#     print(f"{a}/{b}", end=" ")
#     if i < 19:
#         print("+", end=" ")
#
#     # 更新下一个分数的分子和分母
#     a, b = a + b, a
#
# print(f"\n前20项之和为: {sum_series}")

"""
【程序 25】
题目:求1+2!+3!+...+20!的和
1.程序分析:此程序只是把累加变成了累乘
"""
#方法一
# n=0
# s=0
# t=1
# for n in range(1,21):
#     t*=n
#     s += t
# print('1!+ 2!+3!+..+ 20!=%d' % s)

#方法二
# l= range(1,21)
# def op(x):
#     r=1
#     for i in range(1,x + 1):
#         r*=i
#     return r
# s= sum(map(op,l))
# print('1!+ 2!+ 3!+ .. + 20!= %d' % s)

"""
【程序 26】题目:利用递归方法求 5!。
1.程序分析:递归公式:fn=fn1*4!
"""
# def fact(j):
#     """
#     使用递归方法计算阶乘
#     :param j: 需要计算阶乘的数
#     :return: j的阶乘
#     """
#     if j == 0 or j == 1:
#         return 1
#     else:
#         return j * fact(j - 1)
#
# # 计算并打印0!到5!的结果
# for i in range(6):  # 修改为range(6)以包含5!
#     print('%d! = %d' % (i, fact(i)))

"""
【程序 27】
题目:利用递归函数调用方式，将所输入的5个字符，以相反顺序打印出来。
"""
# str = input("请输入5个字符：")
# restr = ""
# for i in range(len(str)-1,-1,-1):
#     restr += str[i]
# print(restr)
# def reverse_print(s):
#     """
#     使用递归方式将字符串反向打印
#     :param s: 输入的字符串
#     """
#     # 递归终止条件：字符串为空时返回
#     if len(s) == 0:
#         return
#     else:
#         # 先递归处理除第一个字符外的子串
#         reverse_print(s[1:])
#         # 再打印第一个字符
#         print(s[0], end='')
#
# # 获取用户输入
# str_input = input("请输入字符串：")
#
# # 调用递归函数进行反向打印
# reverse_print(str_input)
# print()  # 换行

"""
【程序 28】
题目:有5个人坐在一起，
问第五个人多少岁?他说比第4个人大2岁。
问第4个人岁数，他说比第3个人大2岁。
问第3个人，又说比第2人大两岁。
问第2个人，说比第一个人大两岁。
最后问第一个人，他说是10岁。请问第五个人多大?
1.程序分析:利用递归的方法，递归分为回推和递推两个阶段。要想知道第五个人岁数，需知道
第四人的岁数，依次类推，推到第一人(10岁)，再往回推。
"""
# def age(n):
#     """
#     使用递归方法计算第n个人的年龄
#     :param n: 人员序号(1-5)
#     :return: 第n个人的年龄
#     """
#     # 边界条件和输入验证
#     if n <= 0:
#         raise ValueError("人员序号必须大于0")
#
#     # 递归基础条件：第一个人10岁
#     if n == 1:
#         return 10
#     else:
#         # 递归关系：每个人比前一个人大2岁
#         return age(n - 1) + 2
#
# # 计算并打印第五个人的年龄
# try:
#     result = age(5)
#     print(f"第五个人的年龄是: {result}岁")
# except ValueError as e:
#     print(f"错误: {e}")

"""
【程序 29】
题目:给一个不多于5位的正整数，要
求:
一、求它是几位数，
二、逆序打印出各位数字。
"""
# num = int(input("请输入一个不多于5位的正整数："))
# def print_digits(num):
#     """
#     打印数字的位数和逆序打印各位数字
#     :param num: 输入的正整数
#     """
# 获取数字的位数
# digits = len(str(num))
# # 逆序打印各位数字
# while num > 0:
#     digit = num % 10
#     print(digit, end=' ')
#     num //= 10
# # 输出数字的位数
# print(f"\n数字的位数是: {digits}位")

"""
【程序 30】
题目:一个5位数，判断它是不是回文数。即12321是回文数，个位与万位相同，十位与千
位相同。
"""
# def is_palindrome_number_math(num):
#     """
#     使用数学方法判断一个5位数是否为回文数
#     :param num: 输入的5位数
#     :return: 是否为回文数
#     """
#     # 检查是否为5位数
#     if num < 10000 or num > 99999:
#         return False
#
#     # 提取各位数字
#     ten_thousands = num // 10000  # 万位
#     thousands = (num // 1000) % 10  # 千位
#     tens = (num // 10) % 10  # 十位
#     units = num % 10  # 个位
#
#     # 判断是否为回文数：个位与万位相同，十位与千位相同
#     return units == ten_thousands and tens == thousands
#
# # 获取用户输入
# num = int(input("请输入一个5位数："))
#
# # 判断并输出结果
# if is_palindrome_number_math(num):
#     print(f"{num} 是回文数")
# else:
#     print(f"{num} 不是回文数")

"""
【程序 31】
题目:请输入星期几的第一个字母来判断一下是星期几，如果第一个字母一样，则继续判断第二个字母。
1.程序分析:用情况语句比较好，如果第一个字母一样，则判断用情况语句或if语句判断第二个字母。
"""


# def judge_weekday_v2():
#     """
#     通过输入字母判断星期几 - 分步骤判断版本
#     """
#     first = input("请输入星期几的第一个字母: ").upper()
#
#     if first == 'M':
#         print("Monday (星期一)")
#     elif first == 'W':
#         print("Wednesday (星期三)")
#     elif first == 'F':
#         print("Friday (星期五)")
#     elif first == 'T':
#         second = input("请输入第二个字母: ").upper()
#         if second == 'U':
#             print("Tuesday (星期二)")
#         elif second == 'H':
#             print("Thursday (星期四)")
#         else:
#             print("输入错误")
#     elif first == 'S':
#         second = input("请输入第二个字母: ").upper()
#         if second == 'A':
#             print("Saturday (星期六)")
#         elif second == 'U':
#             print("Sunday (星期日)")
#         else:
#             print("输入错误")
#     else:
#         print("输入错误")
#
# # 调用函数
# judge_weekday_v2()

"""
【程序 32】
题目: Press any key to change color, do you want to try it. Please hurry up!
"""
# import random
# def enhanced_color_changer():
#     """
#     增强版按键变色程序
#     """
#     # 使用emoji来模拟颜色变化效果
#     color_emojis = ["🔴", "🟢", "🟡", "🔵", "🟣", "🩵", "⚪"]
#     messages = ["太棒了！", "真好看！", "好漂亮！", "真有趣！", "再来一次！"]
#
#     print("🌈 欢迎使用变色程序 🌈")
#     print("按回车键改变颜色，输入 'quit' 或 'q' 退出")
#     print("-" * 30)
#
#     count = 0
#     while True:
#         user_input = input("👉 ")
#
#         if user_input.lower() in ['q', 'quit']:
#             print("👋 感谢使用，再见！")
#             break
#
#         # 随机选择emoji和消息
#         emoji = random.choice(color_emojis)
#         message = random.choice(messages)
#
#         print(f"{emoji} {message}")
#         count += 1
#         print(f"已经变了 {count} 次颜色")
#         print("-" * 30)
#
# # 运行程序
# if __name__ == "__main__":
#     enhanced_color_changer()

"""
【程序 33】题目:学习gotoxy()与 clrscr()函数
搞不懂，先放着
"""

"""
【程序 36】题目:求 100之内的素数
"""
# def is_prime(n):
#     """判断一个数是否为素数"""
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
#
# def find_primes_under_100():
#     """找出100以内的所有素数"""
#     primes = []
#     for num in range(2, 100):
#         if is_prime(num):
#             primes.append(num)
#     return primes
#
# # 主程序
# if __name__ == "__main__":
#     primes = find_primes_under_100()
#
#     print("100以内的素数有:")
#     for i, prime in enumerate(primes):
#         print(f"{prime:3d}", end="  ")
#         # 每行显示10个数字
#         if (i + 1) % 10 == 0:
#             print()
#
#     print(f"\n\n总共找到 {len(primes)} 个素数")

"""
【程序 37】
题目:对10个数进行排序
1.程序分析:可以利用选择法,即从后9个比较过程中,选择一个最小的与第一个元素交换,下次类推，即用第二个元素与后8个进行比较，并进行交换。
"""
# def selection_sort(numbers):
#     """
#     使用选择排序算法对数组进行升序排序
#     :param numbers: 待排序的数字列表
#     :return: 排序后的列表
#     """
#     n = len(numbers)
#
#     # 外层循环控制排序轮数
#     for i in range(n):
#         # 假设当前位置i就是最小值的位置
#         min_index = i
#
#         # 内层循环在未排序部分寻找真正的最小值
#         for j in range(i + 1, n):
#             if numbers[j] < numbers[min_index]:
#                 min_index = j  # 更新最小值的索引
#
#         # 如果找到更小的元素，则交换位置
#         if min_index != i:
#             numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
#
#     return numbers
#
# def main():
#     """主函数：获取用户输入并进行排序"""
#     print("请输入10个数字：")
#     numbers = []
#
#     # 获取10个数字输入
#     for i in range(10):
#         while True:
#             try:
#                 num = float(input(f"请输入第{i + 1}个数字: "))
#                 numbers.append(num)
#                 break
#             except ValueError:
#                 print("输入无效，请输入一个数字！")
#
#     print(f"\n原始数组: {numbers}")
#
#     # 复制数组进行排序（保留原数组）
#     sorted_numbers = numbers.copy()
#     selection_sort(sorted_numbers)
#
#     print(f"排序后数组: {sorted_numbers}")
#
#
# # 运行程序
# if __name__ == "__main__":
#     main()

"""
【程序 38】
题目:求一个3*3矩阵对角线元素之和1.程序分析:利用双重 for循环控制输入二维数组，再将 a[i][i]累加后输出。
"""


# def calculate_diagonal_sum():
#     """
#     计算3*3矩阵主对角线元素之和
#     主对角线元素是a[0][0], a[1][1], a[2][2]
#     """
#     # 创建3*3矩阵
#     matrix = []
#
#     print("请输入3*3矩阵的元素:")
#
#     # 使用双重for循环控制输入二维数组
#     for i in range(3):
#         row = []
#         for j in range(3):
#             while True:
#                 try:
#                     element = float(input(f"请输入第{i + 1}行第{j + 1}列的元素: "))
#                     row.append(element)
#                     break
#                 except ValueError:
#                     print("输入无效，请输入一个数字！")
#         matrix.append(row)
#
#     # 显示输入的矩阵
#     print("\n输入的矩阵为:")
#     for i in range(3):
#         for j in range(3):
#             print(f"{matrix[i][j]:6.1f}", end=" ")
#         print()
#
#     # 计算主对角线元素之和
#     diagonal_sum = 0
#     diagonal_elements = []
#
#     for i in range(3):
#         diagonal_sum += matrix[i][i]
#         diagonal_elements.append(matrix[i][i])
#
#     # 输出结果
#     print(f"\n主对角线元素为: {diagonal_elements}")
#     print(f"主对角线元素之和为: {diagonal_sum}")
#
#     return diagonal_sum


# def main():
#     """主函数"""
#     print("=== 3*3矩阵对角线元素求和程序 ===")
#     result = calculate_diagonal_sum()
#     print(f"\n最终结果: {result}")
#
#
# # 运行程序
# if __name__ == "__main__":
#     main()

"""
【程序 39】
题目:有一个已经排好序的数组。现输入一个数，要求按原来的规律将它插入数组中。
1.程序分析:首先判断此数是否大于最后一个数，然后再考虑插入中间的数的情况，
插入后此元素之后的数，依次后移一个位置。
"""
# def insert_into_sorted_array():
#     sorted_array = [1,3,5,7,9,11,13,15,17,19]
#     print(f"原始数组：{sorted_array}")
#     try:
#         num = float(input("请输入要插入的数字："))
#     except ValueError:
#         print("输入无效，请输入一个数字！")
#         return
#     result = insert_number(sorted_array, num)
#     print(f"插入后的数组: {result}")
# def insert_number(arr, num):
#     new_arr = arr.copy()
#     if num > new_arr[-1]:
#         new_arr.append(num)
#         return new_arr
#     if num < new_arr[0]:
#         new_arr.insert(0, num)
#         return new_arr
#     for i in range(len(new_arr)):
#         if num <= new_arr[i]:
#             new_arr.insert(i, num)
#             return new_arr
#     new_arr.append(num)
#     return new_arr
#
# # 运行程序入口
# if __name__ == "__main__":
#     insert_into_sorted_array()

"""
【程序 40】
题目:将一个数组逆序输出。
1.程序分析:用第一个与最后一个交换。
"""
# init_array = [1,2,3,4,5,6,7,8,9,10]
# def reverse_array(arr):
#     """
#     将数组逆序输出
#     :param arr: 输入的数组
#     :return: 逆序输出的数组
#     """
#     start = 0
#     end = len(arr) - 1
#     while start < end:
#         arr[start], arr[end] = arr[end], arr[start]
#         start += 1
#         end -= 1
#     return arr
# if __name__ == "__main__":
#     print(f"原始数组：{init_array}")
#     result = reverse_array(init_array)
#     print(f"逆序输出的数组：{result}")

"""
【程序 41】
题目:学习static定义静态变量的用法
在Python中没有像C/C++中的static关键字来定义静态变量。但是，我们可以使用类属性或函数属性来模拟静态变量的行为。
"""
# class StaticExample:
#     # 类属性，相当于静态变量
#     static_var = 0
#
#     def increment_static_var(self):
#         # 访问和修改类属性
#         StaticExample.static_var += 1
#         return StaticExample.static_var
#
#     @classmethod
#     def get_static_var(cls):
#         # 类方法访问类属性
#         return cls.static_var
#
#
# # 使用示例
# print("初始值:", StaticExample.static_var)
#
# obj1 = StaticExample()
# print("obj1.increment_static_var():", obj1.increment_static_var())  # 输出: 1
#
# obj2 = StaticExample()
# print("obj2.increment_static_var():", obj2.increment_static_var())  # 输出: 2
#
# print("通过类访问:", StaticExample.get_static_var())  # 输出: 2
"""
【程序 42】
题目:学习使用 auto 定义变量的用法
"""
"""
【程序43】
题目:学习使用 static 的另一用法。
"""

"""
【程序 44】
题目:学习使用 external的用法。
"""
# import external
# if name_=='_main_'
#     print external.add(10,20)

"""
【程序 45】
题目:学习使用register定义变量的方法，
"""
