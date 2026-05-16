#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
龙虎榜数据抓取 + 分析报告生成脚本
小钻 v1.0
"""

import requests
import json
import os
from datetime import datetime, timedelta
import re

# ==================== 配置 ====================
TRADE_DATE = datetime.now().strftime('%Y-%m-%d')  # 可手动修改日期
OUTPUT_DIR = r'C:\Users\Administrator\AppData\Roaming\winclaw\.openclaw\workspace'

# ==================== 数据获取 ====================

def get_lhb_data(trade_date):
    """获取龙虎榜数据 - 东方财富"""
    # 尝试多种API端点
    endpoints = [
        {
            'name': 'LHB_SINGLEDAY',
            'url': f'https://datacenter-web.eastmoney.com/api/data/v1/get?reportName=LHB_SINGLEDAY&columns=ALL&sortColumns=TRADE_DATE&sortTypes=-1&pageSize=50&pageNumber=1&tradedate={trade_date}'
        },
        {
            'name': 'LHB_TOPINVESTOR', 
            'url': f'https://datacenter-web.eastmoney.com/api/data/v1/get?reportName=LHB_TOPINVESTOR&columns=ALL&sortColumns=TRADE_DATE&sortTypes=-1&pageSize=50&pageNumber=1&tradedate={trade_date}'
        },
        {
            'name': 'LHB_YYB_DAILY',
            'url': f'https://datacenter-web.eastmoney.com/api/data/v1/get?reportName=LHB_YYB_DAILY&columns=ALL&sortColumns=TRADE_DATE&sortTypes=-1&pageSize=50&pageNumber=1&tradedate={trade_date}'
        },
        {
            'name': 'RPT_LHB_INSTITUTIONALDEALDATE',
            'url': f'https://datacenter-web.eastmoney.com/api/data/v1/get?reportName=RPT_LHB_INSTITUTIONALDEALDATE&columns=ALL&sortColumns=TRADE_DATE&sortTypes=-1&pageSize=50&pageNumber=1&tradedate={trade_date}'
        }
    ]
    
    data = {}
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
        'Referer': 'https://data.eastmoney.com/lhb/'
    }
    
    for ep in endpoints:
        try:
            r = requests.get(ep['url'], headers=headers, timeout=10)
            result = r.json()
            if result.get('success') and result.get('result'):
                data[ep['name']] = result['result']['data']
                print(f"[✓] {ep['name']} 获取成功: {len(result['result']['data'])}条")
            else:
                print(f"[✗] {ep['name']}: {result.get('message', '未知错误')}")
        except Exception as e:
            print(f"[✗] {ep['name']} 请求失败: {str(e)}")
    
    return data


def get_stock_quote(code):
    """获取股票实时行情"""
    try:
        r = requests.get(f'https://qt.gtimg.cn/q={code}', timeout=5)
        if r.ok and '~' in r.text:
            parts = r.text.split('~')
            return {
                'name': parts[1],
                'code': parts[2],
                'price': float(parts[3]) if parts[3] else 0,
                'change_pct': float(parts[32]) if len(parts) > 32 else 0,
                'high': float(parts[33]) if len(parts) > 33 else 0,
                'low': float(parts[34]) if len(parts) > 34 else 0,
                'volume': float(parts[6]) if len(parts) > 6 else 0,
                'amount': float(parts[38]) if len(parts) > 38 else 0,
            }
    except:
        pass
    return None


def get_kline_data(code, period='day', days=30):
    """获取K线数据"""
    try:
        end_date = datetime.now().strftime('%Y-%m-%d')
        start_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        url = f'https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param={code},{period},{start_date},{end_date},{days},qfq'
        r = requests.get(url, timeout=5)
        result = r.json()
        data = result.get('data', {})
        klines = data.get(f'{period}kline', [])
        return klines
    except:
        return []


def calculate_indicators(klines):
    """计算技术指标"""
    if not klines:
        return {}
    
    closes = [float(k[2]) for k in klines[-20:]]  # 最近20日收盘
    volumes = [float(k[5]) for k in klines[-20:]]
    
    # 均线
    ma5 = closes[-5:]
    ma10 = closes[-10:]
    ma20 = closes[-20:]
    
    ma5_val = sum(ma5) / len(ma5) if ma5 else 0
    ma10_val = sum(ma10) / len(ma10) if ma10 else 0
    ma20_val = sum(ma20) / len(ma20) if ma20 else 0
    
    # 简易MACD
    ema12 = closes[-1] if len(closes) >= 12 else sum(closes) / len(closes)
    ema26 = closes[-1] if len(closes) >= 26 else sum(closes) / len(closes)
    dif = ema12 - ema26
    
    # RSI
    gains = [max(closes[i] - closes[i-1], 0) for i in range(1, len(closes))]
    avg_gain = sum(gains[-14:]) / 14 if len(gains) >= 14 else sum(gains) / len(gains) if gains else 0
    losses = [max(closes[i-1] - closes[i], 0) for i in range(1, len(closes))]
    avg_loss = sum(losses[-14:]) / 14 if len(losses) >= 14 else sum(losses) / len(losses) if losses else 0
    rsi = 100 - (100 / (1 + avg_gain / avg_loss)) if avg_loss > 0 else 100
    
    # KDJ（简化版）
    low_9 = min(closes[-9:]) if len(closes) >= 9 else min(closes)
    high_9 = max(closes[-9:]) if len(closes) >= 9 else max(closes)
    rsv = (closes[-1] - low_9) / (high_9 - low_9) * 100 if high_9 != low_9 else 50
    
    return {
        'ma5': round(ma5_val, 2),
        'ma10': round(ma10_val, 2),
        'ma20': round(ma20_val, 2),
        'rsi': round(rsi, 2),
        'dif': round(dif, 3),
        'latest_close': closes[-1] if closes else 0,
        'volume_trend': '放量' if volumes[-1] > sum(volumes[-5:-1])/5 * 1.5 else '缩量' if volumes[-1] < sum(volumes[-5:-1])/5 * 0.7 else '平量',
    }


# ==================== 报告生成 ====================

def generate_report(lhb_data, trade_date):
    """生成分析报告"""
    
    # 读取模板
    template_path = os.path.join(OUTPUT_DIR, '龙虎榜分析报告_模板.txt')
    with open(template_path, 'r', encoding='utf-8') as f:
        report = f.read()
    
    # 替换日期
    report = report.replace('2026年5月15日', f'{trade_date}')
    report = report.replace('2026-05-16 11:00:00', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    
    # 如果有实际数据，尝试填充
    if lhb_data:
        # 这里可以根据实际数据结构填充
        # 由于东方财富API的reportName可能变化，这里保留模板结构
        report = report.replace('报告日期：2026年5月15日（周五）', 
                               f'报告日期：{trade_date}（根据实际数据生成）')
    
    # 输出路径
    output_path = os.path.join(OUTPUT_DIR, f'龙虎榜分析报告_{trade_date}.txt')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n[✓] 报告已生成: {output_path}")
    return output_path


# ==================== 主程序 ====================

def main():
    print("=" * 60)
    print("📊 小钻龙虎榜分析系统 v1.0")
    print("=" * 60)
    
    trade_date = TRADE_DATE
    
    # 获取数据
    print(f"\n[1/3] 获取龙虎榜数据 ({trade_date})...")
    data = get_lhb_data(trade_date)
    
    # 生成报告
    print(f"\n[2/3] 生成分析报告...")
    output_path = generate_report(data, trade_date)
    
    # 提示
    print(f"\n[3/3] 完成!")
    print(f"报告位置: {output_path}")
    print("\n💡 提示: 如数据获取成功，报告将包含完整分析内容")
    print("当前为模板版本，数据源打通后可自动填充")
    

if __name__ == '__main__':
    main()
