"""
对异常进行处理
"""
try:
    print("123")
except NameError:
    print("未定义变量")
except:
    print("未知错误")
else:
    print("没有异常")
finally:
    print("无论是否发生异常，都会执行")

"""
Exception,万能异常，可以捕获任意异常类型
"""
try:
    print(a)
except Exception as exp:
    print("未知错误")


try:
    print(a)
except Exception:
    print("未知错误")
else:
    print("真开心")
finally:
    print("无论是否发生异常，都会执行")


"""
raise:抛出一个异常
"""
raise Exception("自定义异常")

