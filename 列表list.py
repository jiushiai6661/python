lst = [1, 2, "abc", True]
print(lst[0])
lst[1] = 99  # 修改
lst.append(10)   # 末尾追加
lst.insert(0, 5)    # 指定位置插入
lst.pop()         # 删除最后一个，返回删掉的值
lst.remove("abc")  # 根据值删除
lst.sort()          # 排序
len(lst)           # 长度
