# -*- coding: utf-8 -*-

import easyocr
import os
import cv2
import numpy as np

def easyocr_demo():
    # 初始化阅读器（支持中文和英文）
    reader = easyocr.Reader(['ch_sim', 'en'])

    # 从文件读取图片
    result = reader.readtext(r'C:\1.png')

    # 或者从 numpy 数组读取
    # screenshot = pyautogui.screenshot()
    # image = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
    # result = reader.readtext(image)

    # 输出结果
    for detection in result:
        bbox, text, confidence = detection
        # print(f'{text}(置信度: {confidence:.2f})')
        print(f'{text}')

def demo2():
    def robust_ocr_from_specific_path(image_path):
        """
        健壮的 OCR 识别函数，包含完整的错误处理
        """
        # 验证文件存在性
        if not os.path.exists(image_path):
            print(f"错误: 文件 '{image_path}' 不存在")
            return None

        # 验证文件格式
        valid_extensions = ['.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.tif']
        file_ext = os.path.splitext(image_path)[1].lower()
        if file_ext not in valid_extensions:
            print(f"错误: 不支持的图片格式 '{file_ext}'")
            print(f"支持的格式: {', '.join(valid_extensions)}")
            return None

        # 验证文件可读性
        try:
            with open(image_path, 'rb') as f:
                pass
        except IOError:
            print(f"错误: 文件 '{image_path}' 无法读取（权限问题？）")
            return None

        # 执行 OCR
        try:
            reader = easyocr.Reader(['ch_sim', 'en'])
            results = reader.readtext(image_path)
            return results
        except Exception as e:
            print(f"OCR 识别错误: {e}")
            return None

    # 使用示例 - 指定 C 盘 1.png
    # 指定 C 盘的图片路径
    image_path = r"C:\1.png"

    print(f"开始识别图片: {image_path}")
    results = robust_ocr_from_specific_path(image_path)

    if results is not None:
        if results:
            print(f"\n识别成功！共找到 {len(results)} 个文本区域：")
            for i, (bbox, text, confidence) in enumerate(results, 1):
                print(f"{text}")
                # print(f"{i}. 文本: '{text}'")
                # print(f"   置信度: {confidence:.4f}")
        else:
            print("识别完成，但未找到任何文本")
    else:
        print("识别失败")

if __name__ == '__main__':
    demo2()