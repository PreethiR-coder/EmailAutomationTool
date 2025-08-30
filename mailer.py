import smtplib, ssl
from email.message import EmailMessage
from config import SMTP_SERVER, SMTP_PORT, SMTP_USER, SMTP_PASS, DRY_RUN

def send_email(to_addr: str, subject: str, body: str, sender: str | None = None):
    sender = sender or SMTP_USER
    if DRY_RUN:
        print(f"[DRY RUN] To:{to_addr}\nSubject:{subject}\n\n{body}")
        return

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = to_addr
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as s:
        s.starttls(context=ssl.create_default_context())
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)
