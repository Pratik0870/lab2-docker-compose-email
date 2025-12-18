import smtplib
import os
from email.message import EmailMessage

def send_email(subject, body):
    sender = os.getenv("SMTP_USER")
    password = os.getenv("SMTP_PASS")
    receiver = os.getenv("ALERT_EMAIL")

    if not sender or not password or not receiver:
        print("Email config missing")
        return

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)

    print("Email sent successfully")
