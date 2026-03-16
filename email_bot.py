import smtplib
import time
from email.mime.text import MIMEText

remetente = "seuemail@gmail.com"
senha = "apppassword"
destinatario = "emaildodestinatario@gmail.com"

if "@gmail.com" not in destinatario:
    print("Email parece estar errado:", destinatario)

for i in range(5): 
    msg = MIMEText("Olá senhor Eduardo. Preciso que me responda no whatsapp.")
    msg["Subject"] = f"Mensagem #{i+1}"
    msg["From"] = remetente
    msg["To"] = destinatario

    with smtplib.SMTP("smtp.gmail.com", 587) as servidor:
        servidor.starttls()
        servidor.login(remetente, senha)
        servidor.send_message(msg)

    print("Email enviado:", i+1)

    time.sleep(3600)  