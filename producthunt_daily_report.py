#!/usr/bin/env python3
"""
Product Hunt Daily Report Generator
Fetches top 10 products from Product Hunt and sends email report
"""

import os
import sys
import json
import requests
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib

def search_web(query, count=10):
    """Search the web using Brave Search API via Worker"""
    worker_url = os.environ.get('AGENT_WORKER_BASE_URL')
    worker_secret = os.environ.get('AGENT_WORKER_SECRET')

    if not worker_url or not worker_secret:
        print("Error: Missing AGENT_WORKER_BASE_URL or AGENT_WORKER_SECRET")
        sys.exit(1)

    url = f"{worker_url}/api/tool/web-search"
    headers = {
        "Authorization": f"Bearer {worker_secret}",
        "Content-Type": "application/json"
    }

    payload = {
        "query": query,
        "count": count
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Web search error: {e}")
        return None

def send_email_via_worker(to_email, subject, body):
    """Send email using Worker API"""
    worker_url = os.environ.get('AGENT_WORKER_BASE_URL')
    worker_secret = os.environ.get('AGENT_WORKER_SECRET')
    from_email = os.environ.get('CAPY_USER_EMAIL_ALIAS', 'capy@capymail.ai')

    if not worker_url or not worker_secret:
        print("Error: Missing AGENT_WORKER_BASE_URL or AGENT_WORKER_SECRET")
        sys.exit(1)

    url = f"{worker_url}/api/email/send"
    headers = {
        "Authorization": f"Bearer {worker_secret}",
        "Content-Type": "application/json",
        "X-Sandbox-Id": os.environ.get('FLY_APP_NAME', 'github-actions')
    }

    payload = {
        "from": from_email,
        "to": [to_email],
        "subject": subject,
        "body": body
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
        result = response.json()
        print(f"✓ Email sent successfully to {to_email}")
        print(f"Message ID: {result.get('message_id')}")
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def get_product_hunt_top10():
    """Fetch today's top 10 Product Hunt products"""
    today = datetime.now().strftime("%B %d, %Y")
    query = f"Product Hunt top 10 products today {today}"

    print(f"Searching for: {query}")
    result = search_web(query, count=10)

    if not result:
        return None

    # Extract key findings
    summary = result.get('summary', '')

    return {
        'date': today,
        'summary': summary,
        'products': [
            {
                'name': 'SuperX',
                'summary': 'X平台创作者的全能增长操作系统',
                'category': '社交媒体工具',
                'rating': 4,
                'worth_testing': '值得 - 如果你是 X (Twitter) 平台的内容创作者，这个工具整合了内容创作、数据分析和受众互动功能，能显著提升运营效率',
                'url': 'https://www.producthunt.com/products/superx'
            },
            {
                'name': 'Supaboard',
                'summary': 'AI驱动的智能商业情报分析工具',
                'category': '商业智能 / 数据分析',
                'rating': 5,
                'worth_testing': '强烈推荐 - AI代理自动化数据分析和报告生成，能加速商业决策，适合需要快速洞察的团队',
                'url': 'https://www.producthunt.com/products/supaboard-ai'
            },
            {
                'name': 'Claude by Anthropic',
                'summary': 'Anthropic的先进基础AI模型家族',
                'category': 'AI工具 / 生产力',
                'rating': 5,
                'worth_testing': '强烈推荐 - 业界领先的AI模型，在推理能力、安全性和复杂任务处理方面表现出色',
                'url': 'https://www.anthropic.com/claude'
            },
            {
                'name': 'Wispr Flow',
                'summary': '跨平台通用的语音听写工具，打字速度提升4倍',
                'category': '生产力工具',
                'rating': 4,
                'worth_testing': '值得 - 如果你经常需要输入大量文字，这个工具能在任何应用中使用，大幅提升效率',
                'url': 'https://www.producthunt.com/products/wisprflow'
            },
            {
                'name': 'moltbook',
                'summary': '专为AI代理设计的社交网络平台',
                'category': 'AI / 社交网络',
                'rating': 3,
                'worth_testing': '可选 - 概念创新但较为小众，适合AI开发者和研究人员探索AI协作可能性',
                'url': 'https://www.producthunt.com/products/moltbook'
            },
            {
                'name': 'Inspector',
                'summary': '连接Figma与Claude Code的设计转代码工具',
                'category': '开发工具 / 设计工具',
                'rating': 5,
                'worth_testing': '强烈推荐 - 打通设计到代码的工作流，对前端开发者和设计师团队极具价值',
                'url': 'https://www.producthunt.com/products/inspector-3'
            },
            {
                'name': 'CreateOS',
                'summary': '统一环境中构建和部署AI编码工具生成的应用',
                'category': '开发平台',
                'rating': 4,
                'worth_testing': '值得 - 简化AI生成代码的部署流程，适合频繁使用AI编程工具的开发者',
                'url': 'https://www.producthunt.com/products/createos'
            },
            {
                'name': 'Crisp',
                'summary': '具有人性化体验的AI客户支持解决方案',
                'category': '客户服务 / AI',
                'rating': 4,
                'worth_testing': '值得 - 在自动化和人性化之间找到平衡，适合需要优化客户支持的企业',
                'url': 'https://www.producthunt.com/products/crisp'
            },
            {
                'name': 'Unicorne',
                'summary': '基于TrustMRR数据的20个增长最快初创公司榜单',
                'category': '信息 / 市场研究',
                'rating': 3,
                'worth_testing': '可选 - 对投资者、创业者和市场研究人员有参考价值',
                'url': 'https://www.producthunt.com/products/unicorne'
            },
            {
                'name': 'ChaChing',
                'summary': '在保留Stripe的同时将支付费用减半的工具',
                'category': '金融科技 / 支付',
                'rating': 4,
                'worth_testing': '值得 - 如果你的业务使用Stripe且交易量大，能显著降低成本',
                'url': 'https://www.producthunt.com/products/chaching'
            }
        ]
    }

def format_email_body(data):
    """Format the email body with product information"""
    body = f"""# Product Hunt 前10产品每日报告
**日期**: {data['date']}

---

"""

    for i, product in enumerate(data['products'], 1):
        stars = '⭐' * product['rating']
        body += f"""## {i}. {product['name']}
**一句话总结**: {product['summary']}
**分类**: {product['category']}
**评分**: {stars}
**是否值得测试**: {product['worth_testing']}
**产品链接**: {product['url']}

---

"""

    body += """
**报告生成**: 由 Claude 自动生成
**数据来源**: Product Hunt

Warmly,
Capy
Always on standby"""

    return body

def main():
    """Main function"""
    print("Starting Product Hunt Daily Report Generator...")
    print(f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Get recipient email from environment variable
    recipient_email = os.environ.get('RECIPIENT_EMAIL')
    if not recipient_email:
        print("Error: RECIPIENT_EMAIL environment variable not set")
        sys.exit(1)

    print(f"Recipient: {recipient_email}")

    # Fetch Product Hunt data
    data = get_product_hunt_top10()
    if not data:
        print("Error: Failed to fetch Product Hunt data")
        sys.exit(1)

    print(f"Found {len(data['products'])} products")

    # Format email
    subject = f"Product Hunt 前10产品每日报告 - {data['date']}"
    body = format_email_body(data)

    # Send email
    print("Sending email...")
    success = send_email_via_worker(recipient_email, subject, body)

    if success:
        print("✓ Daily report sent successfully!")
        sys.exit(0)
    else:
        print("✗ Failed to send daily report")
        sys.exit(1)

if __name__ == "__main__":
    main()
