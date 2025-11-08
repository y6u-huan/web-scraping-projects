import csv
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service #导入Chrome服务
from selenium.webdriver.common.by import By #定位器

def search_product(keyword):
    """指定关键字搜索商品"""
    #定位搜索的输入框
    input_label = driver.find_element(By.CSS_SELECTOR,'#searchKeywords')
    input_label.click()  #点击
    input_label.clear()  #清空输入框
    input_label.send_keys(keyword)
    time.sleep(2)
    #定位搜索按钮
    driver.find_element(By.CSS_SELECTOR,'#searchSubmit').click()

def drop_down():
    """实现页面向下滑动"""
    time.sleep(2)
    init_high = 0
    for i in range(10):
        init_high += 1100
        js = f'document.documentElement.scrollTop={init_high}' #边滑边加载
        driver.execute_script(js) #执行js滑动语法
        time.sleep(1)  #每次滑动睡眠1秒钟
def parse_data():
    """解析数据函数"""
    lis = driver.find_elements(By.CSS_SELECTOR,'.general.clearfix>li')
    for li in lis:
        #标题
        name = li.find_element(By.CSS_SELECTOR,'.title-selling-point>a').text
        #价格
        price = li.find_element(By.CSS_SELECTOR,'.def-price').text
        #详情页链接
        href = li.find_element(By.CSS_SELECTOR,'.title-selling-point>a').get_attribute('href')
        print(name,price,href)


        with open('苏宁.csv',mode='a',encoding='utf-8',newline='')as f:
            csv_obj = csv.writer(f)
            csv_obj.writerow([name,price,href])
def get_next_page():
    """翻页的函数逻辑"""
    time.sleep(2)
    #方法一：利用翻页按钮点击翻页，此方式一定要在页面中能够看到翻页标签，否则报错  手动调整下拉高度
    next_obj = driver.find_element(By.ID,'nextPage')
    #定位右上角翻页
    # nex_obj = driver.find_element(By.CSS_SELECTOR,'.page-right').click()
    #方法二：js点击；不需要看到标签页也可以点击
    driver.execute_script('arguments[0].click',next_obj)
    next_obj.click()
if __name__ == '__main__':

    service = Service(executable_path='./chromedriver.exe') #executable_path 指定驱动路径
    driver = webdriver.Chrome(service=service) #传入服务对象，实例化一个浏览器对象

    driver.get('https://www.suning.com/')
    driver.implicitly_wait(10) #结合隐式等待，让数据加载完全，再进行定位

    #将窗口最大化
    driver.maximize_window()
    #调用搜索函数
    search_product('电脑')
    #调用滑动函数
    drop_down()
    #调用解析数据函数
    parse_data()
    #调用翻页函数
    get_next_page()


    input()
