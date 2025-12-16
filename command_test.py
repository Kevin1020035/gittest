#!/usr/bin/env python
import os
import difflib
from datetime import datetime

class Homework:

    def __init__(self, input_file1, input_file2):

        self.today = datetime.now().strftime("Update time: %Y/%m/%d-%H:%M:%S")   # 自訂更新時間格式
        self.output_log = rf"C:\Users\qwer1\OneDrive\Desktop\課程資料\第四周課程\version_info.log"  # 檔案輸出路徑(絕對位置)

        self.filenames = [input_file1, input_file2]

        self.input_files = [
            rf"C:\Users\qwer1\OneDrive\Desktop\課程資料\第四周課程\{input_file1}",  # 來源檔案路徑
            rf"C:\Users\qwer1\OneDrive\Desktop\課程資料\第四周課程\{input_file2}",  # r 不把\當作跳脫字元
        ]                                                                         # f 讓{}能放變數

        for file_path in self.input_files:       
            if not os.path.exists(file_path):    # 確認檔案是否存在
                print(f"❌ 檔案不存在：{file_path} ❌")
                exit(1)

        with open(self.output_log, "w") as out:  # 清除檔案並將內容輸出到檔案中
            out.write(self.today + "\n")

    ########################################
    # part1
    ########################################
    def get_version(self, *keys):

        #keywords = {key: None for key in keys}                 # 可以根據輸入的數量改變keyword的數量
        keywords = {}
        for k in keys:
            keywords[k] = None                                 # 不推薦用none，Null較為合適

        with open(self.input_files[0], "r") as file:           # 開啟檔案
            for line in file:                                  # 逐行讀取
                lower_line = line.lower()                      # 將字串轉換為小寫
                for keyword in keywords:                       # 從第一個keyword開始檢查
                    if keyword in lower_line:
                        parts = lower_line.split(keyword, 1)   # 分割段落，從keyword後
                        if len(parts) > 1:                     # 確認patrs內元素超過1
                            version_part = parts[1].strip()    # 取得切割後的第二部分，也就是keyword後面的字
                            keywords[keyword] = version_part.split()[0]  # 根據空格分開，取第一個

        with open(self.output_log, "a") as out:                # 'a' 不清除，直接接續寫入
            for key, value in keywords.items():  
                out.write(f"{key}: {value}\n")

    ########################################
    # part2
    ########################################
    def get_lines(self, *keys):

        #keywords = {key: 0 for key in keys}
        keywords = {}
        for key in keys:
            keywords[key] = 0

        result = {}                                   # 紀錄結果

        for input_file in self.input_files:
            keywords1 = keywords.copy()               # 複製一份keywords避免修改到其他的
            with open(input_file, "r") as file:
                for line in file:
                    lower_line = line.lower()         # 轉換為小寫
                    #keys = [k.lower() for k in keys] # 避免輸入的跟要對比的大小寫不同
                    #new_keys =[]                     # 將輸入轉為小寫(非必要)
                    #for k in keys:
                    #    new_keys.append(k.lower())
                    #keys = new_keys
                    for key in keywords:              # 有符合的情況就紀錄+1
                        if key in lower_line:
                            keywords1[key] += 1
            filename = input_file.split("\\")[-1]     # 切割路徑找檔名
            result[filename] = keywords1              # 將該檔案的計數結果存回 result

        with open(self.output_log, "a") as out:
            for filename, keywords in result.items():
                out.write(f"\n== {filename} ==\n")
                for key, value in keywords.items():
                    out.write(f"{key}: {value}\n")

    ########################################
    # part3
    ########################################
    def get_difference(self):
        
        contents = []

        for input_file in self.input_files:    #取得檔案路徑
            with open(input_file, "r") as f:
                contents.append(f.readlines())

        diff = difflib.unified_diff(
            contents[0],                      # 檔案來源1
            contents[1],                      # 檔案來源2
            fromfile=self.input_files[0],     # 顯示的檔案名稱
            tofile=self.input_files[1],       
            n=0,                              # 顯示資料前後各n行
            lineterm="\n",                    # 分隔符號設定
        )

        with open(self.output_log, "a", encoding="utf-8") as out:
            out.write(f"\n== {self.filenames[0]}  vs  {self.filenames[1]} ==\n")
            for line in diff:
                out.write(line)

    ########################################
    # part4
    ########################################
    def get_errorcode(self, *keys):

        #keyword = [key for key in keys]
        keyword = []
        for key in keys:
            keyword.append(key)

        with open(self.output_log, "a", encoding="utf-8") as out:      # 開啟輸出檔案，encoding="utf-8能讀懂中文
            for input_file in self.input_files:                        # 多個檔案作相同處理
                with open(input_file, "r", encoding="utf-8") as f:
                    filename = input_file.split("\\")[-1]
                    out.write(f"\n== {filename} ==\n")
                    for line in f:                                     # 逐行查詢
                        if keyword[0] in line and "err_code" in line:  # 查詢keyword及error code (同時包含)
                            right = line.split("err_code", 1)[1]       # 從err_code切割，取後半部分
                            after = right.split(":", 1)[1].strip()     # 再從:切割，取後半部分，.strip()去除前後空白部分
                            first_field = after.split()[0]             # 根據空白處拆分，取第一部分
                            out.write(f"err_code: {first_field}\n")

#######################################################
# 主程式
#######################################################
if __name__ == "__main__":

    hw = Homework("dmesg_1112.txt", "dmesg_1113.txt")
    hw.get_version("linux version", "gcc version")
    hw.get_lines("gran_size: 64k", "gran_size: 256k")
    hw.get_difference()
    hw.get_errorcode("CPU_SrcID#0_MC#1_Chan#1_DIMM#0")