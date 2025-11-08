"""
	- 课上的搜狗图片案例，先自己实现一遍, 构建查询参数请求数据
	- 将前三页的图片数据保存到文件夹里面
	    有错误需要解决报错<可以根据情况使用（异常捕获 + 请求参数）>

请在下方编写代码
"""
import time

import requests
def gettime():
    now_time = int(time.time() * 1000)
    return str(now_time)


url = 'https://pic.sogou.com/napi/pc/searchList?'
for page in range(0,97,48):

    params = {
    'mode': '1',
    'tagQSign': '风光,3de238f2',
    'start': str(page),#页数
    'xml_len': '48',
    'query': '风景',
    'channel': 'pc_pic',
    'scene': 'pic_result',
    }

    headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Encoding': 'gzip, deflate, br, zstd',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Connection': 'keep-alive',
    'Cookie': 'SUV=00AC4150DF683D0F684FC636A6679923; wuid=1750058550837; FUV=9345b76387eb05593fbc17f6a3b07d1d; SNUID=A02FB6C0EBECD0DAD13F9D52EBEAC943; search_tip=1752832974235',
    'Host': 'pic.sogou.com',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    'X-Time4p': gettime(), #构建时间戳
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    }

    response = requests.get(url=url,params=params,headers=headers)
    html_data = response.json() #转换成json数据格式，方便进行数据处理
    # print(html_data)

    for data in html_data['data']['items']:
        thumbUrl = data['thumbUrl']
        # print(thumbUrl) #图片的网站地址
        img_data = requests.get(url=thumbUrl).content #图片的二进制数据
        file_name = thumbUrl.split('/')[-1] + '.jpg' #以网站最后的一串字符命名
        with open('img//' + file_name,mode='wb') as f:
            f.write(img_data)





