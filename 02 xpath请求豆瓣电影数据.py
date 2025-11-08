"""
1. 豆瓣电影 Top250 数据抓取
目标：爬取豆瓣电影 Top250，提取每部电影的
名称、
评分、
导演、主演，
保存为 CSV 文件。
关键点：
分页规律：https://movie.douban.com/top250?start=25（每页 25 条，共 10 页）
解析方法：使用 CSS 选择器div.item定位电影条目，通过span.title提取名称，span.rating_num提取评分，p.bd中的文本处理导演和主演信息。
异常处理：部分电影可能缺少主演信息，需添加容错逻辑。
"""
import requests
import parsel
import openpyxl

work = openpyxl.Workbook() #创建工作对象
sheet = work.active #使用默认的表进行操作
sheet.append(('名称','评分','导演、主演'))

url = 'https://movie.douban.com/top250?start=25'

headers = {

'accept' : 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',

'cookie' : 'bid=lFNxmwyKlxw; _pk_id.100001.4cf6=b4987db531b3a01b.1744095537.; __utmz=30149280.1744095537.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none); __utmz=223695111.1744095537.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none); __yadk_uid=bDuPnE8Qh3cxNhlhTA3lLMjdCqoj17PN; _pk_ses.100001.4cf6=1; __utma=30149280.1354101136.1744095537.1750328713.1751531836.4; __utmb=30149280.0.10.1751531836; __utmc=30149280; __utma=223695111.281542355.1744095537.1750328713.1751531836.4; __utmb=223695111.0.10.1751531836; __utmc=223695111; ap_v=0,6.0',

'user-agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
}
response = requests.get(url=url,headers=headers)
html_data = response.text
# print(html_data)
#确认数据被获取到了


#数据转换
selector = parsel.Selector(html_data)
#将str数据转换为selector数据

#一次提取
data = selector.xpath('.//ol[@class="grid_view"]/li')

#二次提取
#只有<Selector>才能二次提取数据
for da in data:
    name = da.xpath('.//span[@class="title"]/text()').get()
    score = da.xpath('.//span[@class="rating_num"]/text()').get()
    director =da.xpath('.//div[@class="bd"]/p/text()').get()
    director = ''.join([i.strip()for i in director])
    print(name,score,director,sep='|')
    sheet.append((name,score,director))
work.save('豆瓣.xlsx')



