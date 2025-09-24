import pandas as pd
import datetime as dt
import smtplib
import random

today = dt.date.today()
with open("birthdays.csv") as birthday_file:
    df = pd.read_csv(birthday_file)
    birthday_df = df[(df["day"] == today.day) & (df["month"] == today.month)]
    for index, row in birthday_df.iterrows():
        birthday_number = today.year - int(row['year'])
        letter_filename = f"letter_templates/letter_{random.randint(1, 3)}.txt"
        with open(letter_filename) as letter_file:
            email_body = letter_file.read().replace("[NAME]", row['name'])
            my_email = "sethtester7@gmail.com"  # Seth Tester
            password = "tdlpmuzjgzkvgran"  #"Gerflunk(7)"
            with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
                connection.starttls()
                connection.login(user=my_email, password=password)
                connection.sendmail(
                    from_addr=my_email,
                    to_addrs=row['email'],
                    msg=f"Subject:Test Email Subject\n\nTest Email Body")

# You can run a file for free every day at pythonanywhere.com
# https://www.udemy.com/course/100-days-of-code/learn/lecture/21110124#questions
if False:

    MY_EMAIL = "sethtester7@gmail.com"
    MY_PASSWORD = "tdlpmuzjgzkvgran"
    TO_EMAIL = "sethclose@yahoo.com"
    TRIGGER_DAY = "Wednesday"
    QUOTE_FILE = "quotes.txt"
    SMPT_HOST = "smtp.gmail.com"

    now = dt.datetime.now()
    if now.strftime("%A") == TRIGGER_DAY:
        with open(QUOTE_FILE) as file:
            quote = random.choice(file.readlines())
            print(quote)
            with smtplib.SMTP(SMPT_HOST, port=587) as connection:
                connection.starttls()
                connection.login(user=MY_EMAIL, password=MY_PASSWORD)
                connection.sendmail(
                    from_addr=MY_EMAIL,
                    to_addrs=TO_EMAIL,
                    msg=f"Subject:Happy {TRIGGER_DAY}\n\n{quote}")

    import random

    def retrieve_quotes():
        with open("quotes.txt") as file:
            quote_file = file.readlines()
            quotes = []
            for q in quote_file:
                quote = q[1:q.find("-") - 1].strip().replace('"', "")
                author = q[q.find("-") + 1:].strip()
                quotes.append([quote, author])
            return quotes

    def get_random_quote(quote_list):
        quote = random.choice(quote_list)
        return f'"{quote[0]}" ~ {quote[1]}'


    quotes = retrieve_quotes()
    print(get_random_quote(quotes))


    import datetime as dt

    def nice_print(date_time):
        print(f"{date_time.strftime('%B')} {date_time.day}, {date_time.year}"
              f" is a {now.strftime("%A")} ({now.weekday()})")


    now = dt.datetime.now()
    print(f"{now.month}, {now.day}, {now.year}")
    print(now.month, now.day, now.year, now.hour, now.minute, now.second, now.microsecond)
    print(f"{now.strftime('%B')} {now.day}, {now.year} is a {now.strftime("%A")} ({now.weekday()})")

    nice_print(dt.datetime(year=1974, month=5, day=21))

    import smtplib

    # Simple Mail Transfer Protocol (SMTP)
    #smtp.gmail.com, birthday-tool app, sethclose@gmail.com:  sppu hhhd vvwm oidy
    #smtp.gmail.com, birthday-tool app, sethtester7@gmail.com: tdlp muzj gzkv gran


    my_email = "sethtester7@gmail.com"  # Seth Tester
    to_email = "sethclose@yahoo.com"
    password = "tdlpmuzjgzkvgran"  #"Gerflunk(7)"
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=to_email,
            msg=f"Subject:TEST3\n\nEMAIL BODY")
