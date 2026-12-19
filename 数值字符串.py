print(0b1010101)#0b表示二进制
#同理0o表示八进制，0x表示十六进制
print(round(0.1+0.2,1))#cpp中round为四舍五入
print('''xing
        buxing''')#使用三单双引号进行print多行字符串
print("beijing\nhuanyin")#end默认\n,在要输出的字符串中也可以用反义进行换行
s = "hello"
print(s[0])      # 下标从 0 开始：h
print(s[-1])     # 倒数第一个：o
print(len(s))    # 长度
print(s[1:3])    # 切片，第 1、2 位：el
print(s.upper() )   # 大写
print(s.lower())    # 小写
print(s.strip())    # 去掉首尾空格
print(s.replace("h","x"))
print(s.split(",")) # 按逗号分割成列表
