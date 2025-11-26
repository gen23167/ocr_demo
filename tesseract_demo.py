# -*- coding: utf-8 -*-

from datetime import datetime, timezone
import pytesseract
from PIL import Image
import pyautogui


'''
在Windows上安装步骤:
cmd输入 pip install pytesseract
如果网络下载不成功, 就下载离线包安装

(1)下载 whl 文件离线安装：
1. 访问 https://pypi.org/project/pytesseract/#files
2. 下载对应版本的 whl 文件
3. 离线安装：
pip install 下载的whl文件路径
pip install C:\Python\pytesseract\pytesseract-0.3.13-py3-none-any.whl


(2)Windows平台还要装exe
https://github.com/UB-Mannheim/tesseract/wiki

Path配置
1. 右键点击"此电脑" → "属性"
2. 点击"高级系统设置"
3. 点击"环境变量"
4. 在"系统变量"中找到 `Path`，点击"编辑"
5. 点击"新建"，添加 Tesseract 安装路径：
   C:\Program Files\Tesseract-OCR
6. 点击"确定"保存

## 步骤3：验证 Tesseract 安装

打开命令提示符（cmd）或 PowerShell：

# 验证是否安装成功
tesseract --version
或
tesseract -v
'''

# 测试包可用性
def pytesseract_test_available():
    try:
        import pytesseract
        print("✅ pytesseract 安装成功")
    except ImportError:
        print("❌ pytesseract 安装失败")

# 获取当前时间字符串
def get_utc_time_str():
    """获取带时区的当前时间"""
    # 本地时间
    return datetime.now(timezone.utc).strftime('%Y-%m-%d %H%M%S')

# 截屏, 保存, 识别
def screenshot_ocr_save_demo():
    # 全屏截图
    # screenshot = pyautogui.screenshot()
    # screenshot.save(f'{get_utc_time_str()}.png')

    # 区域截图: pyautogui.screenshot(region=(left, top, right, bottom))
    screenshot = pyautogui.screenshot(region=(518, 80, 1095, 724))
    screenshot.save(f'{get_utc_time_str()}.png')

    # 中文识别不太准确, 英文识别比较准确 chinese ocr not very precise
    text = pytesseract.image_to_string(screenshot, lang='chi_sim+eng')
    print(text)

# 指定图片识别
def image_ocr_demo():
    image = Image.open('C:\1.png')
    text = pytesseract.image_to_string(image, lang='eng+chi_sim')
    print(text)

if __name__ == '__main__':
    screenshot_ocr_save_demo()