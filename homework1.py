try:
    n=int(input())
    num=list(map(int,input().split()))#split用于分割，map(函数,对象)
    with open("data.txt","w") as f:#with as不需要额外写close
        f.write(f'{n}\n')
        f.write(" ".join(map(str,num))+"\n")
except Exception:
    print("不能创建/打开文件")
""" open(name, mode)            mode	含义
                                 "r"	只读，文件不存在就报错
                                 "w"	写，不存在则创建；存在则清空
                                 "a"	追加，在文件末尾添加内容，不清空
                                 "r+"	可读可写            
                                                                         """
try:
    with open("data.txt", "r") as f:
        # 读取第一行(包括末尾的\n，所以后面用上了scrip)
        line1 = f.readline()
        n = int(line1.strip())
        # 读取第二行，分割转成数字列表
        line2 = f.readline()
        nums = list(map(int, line2.strip().split()))
    #.strip()`：去掉字符串开头、结尾的空白（空格、`\n`、`\t`）
    print("n =", n)
    print("数字列表：", nums)
except Exception:
    print("不能创建/打开文件")
