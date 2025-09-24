import smtplib
with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
    connection.starttls()
    connection.login(user="sethtester7@gmail.com", password="tdlpmuzjgzkvgran")
    connection.sendmail(
        from_addr="phony@gmail.com",
        to_addrs="sethclose@yahoo.com",
        msg=f"Subject:Test Email Subject\n\nTest Email Body")