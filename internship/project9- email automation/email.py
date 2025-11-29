import smtplib
import ssl
from email.message import EmailMessage
EMAIL = "yash6642p@gmail.com"
APP_PASSWORD ="rgjvoaptrfezbjf"
RECEIVER ="24tec2aids082@vgu.ac.in"
msg = EmailMessage()
msg["From"] = EMAIL
msg["To"] = RECEIVER
msg["Subject"] = "hello from python"
msg.set_content("this email is shared by madmax by python... ")

context = ssl.create_default_context()

with smtplib.SMTP_SSL("smtp.gmail.com",469,context=context) as server:
    server.login(EMAIL,APP_PASSWORD)
    server.send_message(msg)