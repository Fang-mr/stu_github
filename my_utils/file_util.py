
def print_file_info(file_name:str):
    try:
        file_data = open(file_name,"r")
        print(file_data.read())
    except FileNotFoundError:
        print("文件不存在")
    finally:
        file_data.close()


def append_to_file(file_name:str,data:str):


    with open(file_name,"a") as file_a:
        file_a.write(data)
