import requests
import pandas as pd
import os
import urllib3
from datetime import datetime

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

URL = "https://air.cnemc.cn:18007/HourChangesPublish/GetAllAQIPublishLive"

HEADERS = {
    "Accept": "*/*",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Origin": "https://air.cnemc.cn:18007",
    "Referer": "https://air.cnemc.cn:18007/",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
}

resp = requests.post(URL, headers=HEADERS, data="", timeout=30, verify=False)
resp.raise_for_status()
data = resp.json()
# print(data)
# 根据实际返回结构提取列表（通常是 Data 字段）
stations = data.get("Data", data) if isinstance(data, dict) else data

df = pd.DataFrame(stations)
# print(df)
os.makedirs("data", exist_ok=True)
timestamp = datetime.now().strftime("%Y-%m-%d_%H")
filename = f"data/aqi_{timestamp}.csv"
df.to_csv(filename, index=False, encoding="utf-8-sig")
print(f"已保存: {filename}")