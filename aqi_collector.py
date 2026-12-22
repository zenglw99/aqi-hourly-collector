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
# ---------- 用 TimePointStr 生成文件名 ----------
if "TimePointStr" in df.columns and df["TimePointStr"].notna().any():
    timepoint = str(df["TimePointStr"].dropna().iloc[0])
else:
    # 兜底：字段缺失时退回当前时间，并打印警告
    timepoint = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"⚠️ 未找到 TimePointStr 字段，改用当前时间: {timepoint}")

# 把 "2026-12-22 14:00:00" 这类值清理成合法文件名：只保留数字、字母、下划线、短横线
safe_time = re.sub(r"[^0-9A-Za-z_-]", "_", timepoint)
# 例: "2026-12-22 14:00:00" -> "2026-12-22_14_00_00"

os.makedirs("data", exist_ok=True)
filename = f"data/aqi_{safe_time}.csv"
df.to_csv(filename, index=False, encoding="utf-8-sig")
print(f"✅ 已保存: {filename}  (TimePointStr={timepoint})")
