import requests
import json

# 微信机器人的URL地址
webhook_url = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=f68c02d0-8d0f-4fbf-bec8-3358c504993f"


# 企业微信机器人发送数据
def send_message_to_wechat():
    send_message = f"Hello~\n\n自动通报信息的机器人，已启动工作！\n"
    data = {
        "msgtype": "text",  # 消息类型：文本
        "text": {
            "content": send_message,  # 消息内容
            "mentioned_list": ["@all"],  # @所有人，如果需要的话
        },
    }
    # 发送POST请求
    headers = {"Content-Type": "application/json"}
    response = requests.post(webhook_url, data=json.dumps(data), headers=headers)
    # 打印响应结果
    print(response.text)


if __name__ == "__main__":
    send_message_to_wechat()