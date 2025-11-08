"""
目标网址: https://www.ku6.com/detail/71

作业要求:
    1.用 selenium 采集所需要的数据
    2.需要数据如下所示
        title 视频的标题
        img_url 视频图片对应的url地址
        detail_url 视频详情页url地址
    3.保存为csv数据
请在下方编写代码
"""
import csv
import time

from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.common.by import By

service = Service(executable_path='chromedriver.exe')
driver = webdriver.Chrome(service=service)


driver.get('https://www.ku6.com/detail/71')
driver.implicitly_wait(10)#隐式等待十秒

divs = driver.find_elements(By.CSS_SELECTOR,'.video-item')
# print(len(divs))
time.sleep(2)
for div in divs:
    title = div.find_element(By.CSS_SELECTOR,'h3>a').text
    img_url = div.find_element(By.CSS_SELECTOR,'.video-image-warp>img').get_attribute('src')
    detail_url = div.find_element(By.CSS_SELECTOR,'h3>a').get_attribute('href')
    # print(title,img_url,detail_url)

    with open('酷六.csv', mode='a', encoding='utf-8', newline='') as f:
        csv_obj = csv.writer(f)
        csv_obj.writerow([title, img_url, detail_url])


input()#阻塞浏览器

