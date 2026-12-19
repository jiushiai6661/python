# 定义
stu = {
    "name": "张三",
    "age": 18,
    "score": 90
}
print(stu["name"])        # 直接取，不存在会报错
print(stu.get("age"))     # get，不存在返回 None，更安全
#key 存在就是修改，不存在就是新增
stu["age"] = 19
stu["gender"] = "男"
stu.pop("score")   # 根据 key 删除
del stu["name"]
stu.clear()        # 清空全部
#遍历 & 常用方法
print(stu.keys())    # 拿到所有键
print(stu.values())  # 拿到所有值
print(stu.items())   # 拿到 (键,值) 成对

for k, v in stu.items():
    print(k, v)
