import json
import csv
from main import print_hi
# import pandas as pd
if __name__ == '__main__':
    # dict = (
    #     1,2,3
    # )
    # str = "1,2,3,4"
    # dict_json = json.dumps(str,ensure_ascii=False)
    # str_py = json.loads(dict_json)
    # print(dict_json)
    # print(type(dict_json))
    #
    # print(str_py)
    # print(type(str_py))

    """
    # open函数返回的时一个文件对象，不是文件中的文本数据
    data = open("demo.txt","r")
    # 需使用文件对象的read方法读取文件数据
    print(data.read())

    data.close()

    """

    """ 
    with open("demo.txt","w+") as data:
     # w+ 打开文件，写入内容后原内容被覆盖
     data.write("通过write方法写入的内容")
     # 输出内容为空，因为文件对象data的指针已经到了文件末尾
     print(data.read())
     """

    data = [
        ["姓名","性别"],
        ['1','2'],
        ['4','5'],
        ['7','8']
    ]

    # 使用 csv.reader
    # 拿到csv文件对象
    # with open("csv_demo.csv","r") as f:
    #     reader = csv.reader(f)
    #     # 取出第一行
    #     header = next(reader)
    #     print(f"表头：{header}")
    #     # 遍历后续 行
    #     for row in reader:
    #         print(row)

    # with open("csv_demo.csv","r") as f:
    #     reader = csv.DictReader(f)
    #
    #     for row in reader:
    #         print(row)

    # 写入csv文件

    # data = [
    #     ['姓名', '年龄', '城市'],  # 表头
    #     ['张三', 30, '北京'],
    #     ['李四', 25, '上海'],
    #     ['王五', 28, '深圳']
    # ]
    # with open("csv_demo.csv","w",newline="",) as f:
    #     writer = csv.writer(f)
    #     writer.writerows(data)
    #
    # with open('csv_demo.csv','r',newline='') as f:
    #
    #     writer = csv.DictWriter(f,fieldnames=['姓名','年龄','城市'])
    #     writer.writeheader()
    #     writer.writerows([
    #         {'姓名':'张三','年龄':30,'城市':'北京'},
    #         {'姓名':'王五','年龄':28,'城市':'深圳'},
    #         {'姓名':'李四','年龄':25,'城市':'上海'}
    #     ])
    # with open('csv_demo.csv','r') as f:
    #     read_csv = csv.reader(f)
    #     for row in read_csv:
    #         print(row)

    # with open("dill_back.txt","w",encoding="utf-8") as file:
    #     with open("dill.txt","r",encoding="utf-8") as f:
    #
    #         for line in f:
    #             line = line.strip()
    #             list_data = line.split('，')
    #             if list_data[-1] == "测试":
    #                 file.write( line)

    # 异常
    # try:
    #     open_file = open("test.txt","r",encoding="utf-8")
    #
    # except FileNotFoundError as error:
    #     print(f"异常信息：{error}")
    #     open_file = open("test.txt","w",encoding="utf-8")
    # else:
    #     print("没有异常")
    # finally:
    #     print("不管有没有异常我都会执行")
    #     open_file.close()

    # 模块导入
    # 一、直接导入模块
    import time

    print("开始执行...")
    time.sleep(3)
    print("执行完毕...")
    # 二、导入模块的全部方法
    from time import *

    print("开始执行...")
    sleep(3)
    print("执行完毕...")

    # 三、导入模块的指定方法

    from time import sleep
    print("开始执行...")
    sleep(3)
    print("执行完毕...")