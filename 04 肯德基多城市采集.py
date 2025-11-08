"""
    - 课上肯德基案例, 将北京,上海,广州三个城市的门店信息获取下来
	- 获取下来的信息用print函数打印即可

请在下方实现代码:
"""
import requests
import openpyxl #导入第三方库

work = openpyxl.Workbook()  #要加括号，不然不是实例化对象
sheet = work.active  #使用默认的工作簿
sheet.append(('店铺名称','详细信息','省名','城市名称','专业'))

#第一步  根据传递的城市名称，去获取该城市的数据有多少页

url = 'https://www.kfc.com.cn/kfccda/ashx/GetStoreList.ashx?op=cname'

def get_page(city_name):

    #构建请求参数
    data = {
    'cname':city_name,
    'pid':'' ,
    'pageIndex':'1', #控制页数
    'pageSize':'10' #每一页十条数据
    }

    #data 提交请求参数的关键字
    response = requests.post(url=url,data=data)
    data_count = response.json()['Table'][0]['rowcount']
    # print(data_count) #总的数据条数，确定页数

    if data_count % 10 == 0:
        page_num = data_count // 10
    else:
        page_num = data_count // 10 + 1
    return page_num

    #
    # data_list = json_data['Table1']
    #
    # for data in data_list:
    #     storeName = data['storeName']
    #     addressDetail = data['addressDetail']
    #     provinceName = data['provinceName']
    #     cityName = data['cityName']
    #     pro = data['pro']
    #     print(storeName,addressDetail,provinceName,cityName,pro)



def send_requests(city):
    page_num = get_page(city)  #拿到每一个城市数据有多少页
    print(f'====================正在获取{city}的数据======================')
    for page in range(1,page_num + 1 ):
        data = {
            'cname': city,
            'pid': '',
            'pageIndex': str(page),  # 控制页数
            'pageSize': '10'  # 每一页十条数据
        }

        response = requests.post(url=url, data=data)
        json_data = response.json()
        data_list = json_data['Table1']

        for data in data_list:
            storeName = data['storeName']
            addressDetail = data['addressDetail']
            provinceName = data['provinceName']
            cityName = data['cityName']
            pro = data['pro']
            print(storeName,addressDetail,provinceName,cityName,pro)
            sheet.append((storeName, addressDetail, provinceName, cityName, pro))
if __name__ == '__main__':
    for city in ['北京']:
        send_requests(city)
    work.save('肯德基.xlsx')
