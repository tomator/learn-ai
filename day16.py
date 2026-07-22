try:
    n = int(input("输入数字："))
    print(10/n)
except ZeroDivisionError:
    print("不能除以 0")
except ValueError:
    print("请输入有效数字")