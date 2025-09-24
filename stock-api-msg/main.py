STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

# Get STOCK price increase/decreases between yesterday and the day before yesterday then print("Get News").
import yfinance as yf
ticker = yf.Ticker(STOCK)
history = ticker.history(period="5d", interval="1d")
last_two_closes = history['Close'].iloc[-2:]
last_date = f"{last_two_closes.index[1]:%Y-%m-%d}"
percent_change = 100 * last_two_closes.iloc[1]/last_two_closes.iloc[0] - 100
up_down = "🔺" if percent_change > 0 else "🔻"  # Doesn't work with email
up_down = "UP" if percent_change > 0 else "DOWN"
stock_report = f"{STOCK} {up_down} {percent_change:.2f}%     ({last_date})"
print(f"{stock_report}")

# Get the first 3 news pieces for the COMPANY_NAME.
import requests
import json
import html
import textwrap
API_KEY = "1bcfa0fd8333477792d830f585c2b365"
endpoint = 'https://newsapi.org/v2/everything'
params = {
    'from': '2025-09-01',
    'to': '2025-09-30',
    'sortBy': 'popularity',
    'countryCode': 'US',
    'category': '',
    'language': 'en',
    'pageSize': 100,
    'q': COMPANY_NAME,
    'apiKey': API_KEY,
}
response = requests.get(endpoint, params=params)
response.raise_for_status()
news_data = response.json()
with open("news_data.json", "w") as f:
    json.dump(news_data, f, indent=4)
news_body = ""
for article in news_data['articles'][:3]:
    news_item = (article['title'] + '\n' +
                 article['url'] + '\n' +
                 textwrap.fill(article['description'], width=80) + '\n\n')
    news_body += news_item
    news_body = html.unescape(news_body)
    news_body = news_body.replace('\u2019', "")
    news_body = news_body.replace('\u201c', '')
    news_body = news_body.replace('\u201d', '')
    news_body = news_body.replace('\u2026', '')
    news_body = news_body.replace('\u2018', '')
    news_body = news_body.replace('\u2014', '')
print(news_body)

# Send a separate message with the percentage change and each article's title and description to your phone number.
import smtplib
import os
def send_email(recipient: str, subject: str, body: str) -> None:
    my_email = "sethtester7@gmail.com"
    password = os.environ.get('GMAIL_PW')
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=recipient,
            msg=f"Subject:{subject}\n\n{body}")
send_email(recipient="sethclose@yahoo.com", subject=stock_report, body=news_body)
