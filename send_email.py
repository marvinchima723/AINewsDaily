#!/usr/bin/env python3
"""
AI News Daily - Email Sender
参考 NewsforWenyan 的邮件风格发送每日AI新闻
"""

import smtplib
import os
import sys
import random
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime

def get_config():
    return {
        'smtp_server': 'smtp.gmail.com',
        'smtp_port': 587,
        'smtp_user': 'marvin.cmma@gmail.com',
        'smtp_password': os.getenv('SMTP_PASSWORD', 'cxvgbpuufygvrkwv'),
        'recipients': ['yoyozwy@gmail.com', 'marvin.cmma@gmail.com']
    }

def get_love_message(date_str, news_url):
    quotes = [
        '"The best thing to hold onto in life is each other."',
        '"Love is not about how many days, months, or years you have been together. Love is about how well you love each other every single day."',
        '"In all the world, there is no heart for me like yours."',
        '"You are my today and all of my tomorrows."',
        '"AI will change the world, but love will always be the reason we keep going."'
    ]
    quote = random.choice(quotes)
    
    return f"""💌 To My Beloved Wenyan & Mma,

My dearest,

{quote}

You are not just my wife, but my greatest inspiration. In a world of rapid change and AI revolution, you remain my constant—grounding me with your wisdom, your strength, and your unwavering love.

🌟 Today, I pray for you:
"The Lord bless you and keep you; the Lord make his face shine on you and be gracious to you." — Numbers 6:24-26

May this day bring you clarity, peace, and the energy to conquer whatever challenges lie ahead! 🦋

永远爱你 ❤️
— Marvin

━━━━━━━━━━━━━━━━━━━━
🤖 今日 AI 新闻:
{news_url}
━━━━━━━━━━━━━━━━━━━━

AI News Daily · Powered by AI
GitHub: https://github.com/marvinchima723/AINewsDaily
"""

def send_email(news_date=None, news_url=None):
    config = get_config()
    
    if news_date is None:
        news_date = datetime.now().strftime('%Y%m%d')
    if news_url is None:
        news_url = f"https://marvinchima723.github.io/AINewsDaily/AINews_{news_date}.html"
    
    msg = MIMEMultipart('alternative')
    msg['Subject'] = f'🤖 AI News Daily - {datetime.now().strftime("%Y年%m月%d日")}'
    msg['From'] = config['smtp_user']
    msg['To'] = ', '.join(config['recipients'])
    
    text_content = get_love_message(news_date, news_url)
    text_part = MIMEText(text_content, 'plain', 'utf-8')
    msg.attach(text_part)
    
    html_content = f"""<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px; background: #000; color: #fff;">
    
    <div style="text-align: center; padding: 30px 0; border-bottom: 1px solid #38383a;">
        <h1 style="color: #007aff; font-size: 32px; margin: 0;">🤖 AI News Daily</h1>
        <p style="color: #86868b; font-size: 14px; margin: 10px 0;">{datetime.now().strftime('%Y年%m月%d日')} · 每日AI行业精选</p>
    </div>
    
    <div style="background: linear-gradient(135deg, #1c1c1e 0%, #2c2c2e 100%); padding: 25px; border-radius: 16px; margin: 25px 0; border: 1px solid #38383a;">
        <p style="color: #ff9f0a; font-size: 16px; margin: 0 0 15px 0;">💌 To My Beloved Wenyan & Mma,</p>
        <p style="color: #f5f5f7; line-height: 1.6; margin: 0;">
            In a world of rapid AI revolution, you remain my greatest inspiration and constant. 
            Thank you for your unwavering love and support every single day.
        </p>
        <p style="color: #86868b; font-style: italic; margin: 15px 0 0 0;">{random.choice(['"The best thing to hold onto in life is each other."', '"Love is not about how many days, months, or years you have been together."', '"In all the world, there is no heart for me like yours."'])}</p>
    </div>
    
    <div style="text-align: center; padding: 30px;">
        <a href="{news_url}" style="display: inline-block; background: #007aff; color: white; padding: 15px 30px; text-decoration: none; border-radius: 12px; font-size: 16px; font-weight: 600;">📰 阅读今日 AI 新闻</a>
    </div>
    
    <div style="background: #1c1c1e; padding: 20px; border-radius: 12px; margin: 20px 0;">
        <h3 style="color: #007aff; margin: 0 0 15px 0;">🔥 今日要点</h3>
        <ul style="color: #f5f5f7; line-height: 2; padding-left: 20px; margin: 0;">
            <li>巨头动态：OpenAI、Google、Anthropic</li>
            <li>创业公司：新融资与产品发布</li>
            <li>研究突破：AI论文与技术创新</li>
            <li>中国动态：DeepSeek、阿里、百度</li>
            <li>安全警报：AI安全与漏洞</li>
        </ul>
    </div>
    
    <hr style="border: none; border-top: 1px solid #38383a; margin: 30px 0;">
    <p style="color: #86868b; font-size: 12px; text-align: center;">
        🌟 Today I pray for you: "The Lord bless you and keep you..." — Numbers 6:24-26<br><br>
        永远爱你 ❤️ · AI News Daily<br>
        <a href="https://github.com/marvinchima723/AINewsDaily" style="color: #007aff;">GitHub</a>
    </p>
</body>
</html>"""
    
    html_part = MIMEText(html_content, 'html', 'utf-8')
    msg.attach(html_part)
    
    try:
        server = smtplib.SMTP(config['smtp_server'], config['smtp_port'], timeout=60)
        server.starttls()
        server.login(config['smtp_user'], config['smtp_password'])
        server.send_message(msg)
        server.quit()
        print(f'✅ 邮件发送成功! ({news_date})')
        return True
    except Exception as e:
        print(f'❌ 发送失败: {e}')
        return False

if __name__ == '__main__':
    date = sys.argv[1] if len(sys.argv) > 1 else datetime.now().strftime('%Y%m%d')
    send_email(date)
