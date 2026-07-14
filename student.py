from sys import path_hooks
from pymysql import Connection

class Student:
    def __init__(self, name, age,address):
        self.name = name
        self.age = age
        self.address = address

    # def __le__(self, other):
    #     return self.age <= other.age
    def __lt__(self, other):
        return self.age > other.age





class Phone:

    def __init__(self):
        self.__is_5g_enable = False

    def __check_5g(self):
        if self.__is_5g_enable :
            print("5G已开启")
        else:
            print("5G未开启,使用4G")
    def call_by_5g(self) :

        self.__check_5g()


if __name__ == '__main__':

    try:
        connect = Connection(
            host="localhost",
            port=3306,
            user="root",
            password="123456",
            database="py_connection_db",
            charset="utf8"
        )
        cursor = connect.cursor()
        databases : tuple =  cursor.execute("show databases;")
        print(cursor.fetchall())
    except Exception as error:
        print(error)
    # phone_1 = Phone()
    # phone_1.call_by_5g()
    # student_1 = Student("张三", 18, "上海")
    # student_2 = Student("李四", 18, "北京")
    #
    # print(student_1 <= student_2)
    # for i in range(10):
    #     print(f"当前录入第{i+1}位学生的信息，总共需录入10位学生信息")
    #     name = input("请输入学生姓名：")
    #     age = input("请输入学生年龄：")
    #     address = input("请输入学生地址：")
    #     student = Student(name, age, address)
    #     print(f"学生{i+1}信息录入完成，信息为【学生姓名：{student.name},年龄{student.age},地址{student.address}】")
