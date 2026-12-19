fp=open('not.txt','w')#打开文件 w-->write
print('beijing',file=fp)#将'beijing'输入（写入)到not.txt文件中
fp.close()#关闭文件