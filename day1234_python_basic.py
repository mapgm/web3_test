# 打印 "Hello Web3!"
print("Hello Web3!")

# 计算 1 到 10 的平方并打印
for i in range(1, 11):
    print("Iteration:", i * i)

# 计算列表中偶数的个数
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]
b = 0
for i in a:
    if i % 2 == 0:
        b += 1
print(b)

# 写入字符串到 log.txt
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("这是第一条日志：程序启动成功。\n")
    f.write("这是第二条日志：开始监控价格。\n")

# 读取并打印文件内容
with open("log.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print("读取到的内容如下：")
    print(content)