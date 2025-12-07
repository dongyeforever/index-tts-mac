#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
IndexTTS拼音标注功能使用指南
"""

import re

def show_pinyin_usage():
    """展示拼音标注的使用方法"""
    
    print("IndexTTS拼音标注功能使用指南")
    print("=" * 60)
    print()
    
    print("1. 拼音标注格式:")
    print("   - 格式: 汉字+拼音+声调数字（1-5，5表示轻声）")
    print("   - 声调数字: 1（阴平）、2（阳平）、3（上声）、4（去声）、5（轻声）")
    print("   - 示例: 晕XUAN4、感GAN3觉、衣裳shang5")
    print()
    
    print("2. 拼音标注示例:")
    examples = [
        ("晕XUAN4是一种GAN3觉", "指定'晕'读第四声，'感'读第三声"),
        ("受不liao3你了", "指定'了'读第三声"),
        ("衣裳不读衣chang2，而是读衣shang5", "指定'裳'在'衣裳'中读轻声"),
        ("不zuo1死就不会死", "指定'作'读第一声"),
        ("最zhong4要的是：不要chong2蹈覆辙", "分别指定'重'的不同读音")
    ]
    
    for text, explanation in examples:
        print(f"   文本: {text}")
        print(f"   说明: {explanation}")
        print()
    
    print("3. 注意事项:")
    print("   - 拼音字母不区分大小写")
    print("   - 拼音与汉字之间不需要空格")
    print("   - 一个汉字只能对应一个拼音标注")
    print("   - 轻声用数字5表示")
    print("   - 对于j/q/x开头的拼音，ü应写作u或v")
    print()
    
    print("4. 使用场景:")
    print("   - 多音字标注（如: 行XING2走 vs 银行HANG2）")
    print("   - 特殊读音标注（如: 衣裳shang5）")
    print("   - 方言或特殊发音需求")
    print("   - 纠正模型默认读音错误")
    print()
    
    print("5. WebUI使用方法:")
    print("   - 在文本输入框中直接输入带拼音标注的文本")
    print("   - 例如: 在输入框中输入'晕XUAN4是一种GAN3觉'")
    print("   - 点击生成按钮即可获得正确读音的语音")
    print()
    
    print("=" * 60)
    print("使用示例:")
    print()
    print("输入: 他在银行HANG2工作，每天步行XING2上班")
    print("效果: 模型会正确区分'行'的两个不同读音")
    print()
    print("输入: 这件衣裳shang5很漂亮")
    print("效果: 模型会将'裳'读成轻声")

if __name__ == "__main__":
    show_pinyin_usage()
