"""
    根据下方出现的电话号码进行加密

    需求:
        最终效果: 181****5458
"""
import re

tel = "18123115458"
def func(x):
    str1 = x.group()
    #.group  在正则中代表去匹配字符串，并把内容提取出来
    print('匹配到的数据为：',str1)
    res = str1[:3] + '****' + str1[-4:]
    #切片取值的概念 [ ]左闭右开，从0开始取值，[:3]意思是,0:1,1:8,2:1
    return res

result = re.sub('\d{11}',func,tel)
print(result)