#1.email sending using python code:
import smtplib
sender_mail = "medidausha15@gmail.com"
receiver_mail = "pasupureddygreeshma@gmail.com"
password = "jird vxus jfzo pyom" #16 digit pass key
server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(sender_mail,password)

msg='''Hi dear,
I just want to share you something regarding my learning!!!
Just now I have learnt to send an E-mail using python code.
I am very excited to learn that and I am very intersted to learn new things.


Thanks & Regards,
Usha Medida'''
server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(sender_mail,password)
server.sendmail(sender_mail,receiver_mail,msg)
server.quit()
print("Mail Sent Successfully!")


#2.bulk mail sending using python code:
import smtplib

sender = "medidausha15@gmail.com"
password = "jird vxus jfzo pyom"  # 16 digit pass key

contacts = [
    {"name": "greeshma", "email": "pasupureddygreeshma@gmail.com"},
    {"name": "sumanth", "email": "sumanthmedida@gmail.com"},
    {"name": "praveen", "email": "praveen@gmail.com"},
]

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)

for contact in contacts:

    msg = f"""Hi {contact["name"]},

Hope you are doing well.

I am very excited to share this news with you.
I have just learnt how to send emails using Python.

Thanks & Regards,
Usha Medida
"""

    server.sendmail(sender, contact["email"], msg)
    print(f"Mail sent to {contact['email']}")

server.quit()

print("All emails sent successfully!")

#3.bulk mail sending with subject line using python code:
import smtplib
from email.message import EmailMessage
sender = "medidausha15@gmail.com"
password = "jird vxus jfzo pyom"  # 16 digit pass key

contacts = [
    {"name": "greeshma", "email": "pasupureddygreeshma@gmail.com"},
    {"name": "sumanth", "email": "sumanthmedida@gmail.com"},
    {"name": "praveen", "email": "praveenmudhiraj@gmail.com"},
]
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)
for contact in contacts:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = contact["email"]
    msg["Subject"] = f"Hello {contact['name']}!"
    message = f"""Hi {contact["name"]},

Hope you are doing well.

I am very excited to share this news with you.
I have just learnt how to send emails using Python
and I am very interested in learning new things ahead.

Thanks & Regards,
Usha Medida
"""
    msg.set_content(message)
    server.send_message(msg)
    print(f"Mail sent to {contact['email']}")
server.quit()
print("All emails sent successfully!")

#4.email sending with attachment using python code:
import smtplib
from email.message import EmailMessage
sender = "medidausha15@gmail.com"
receiver = "pasupureddygreeshma@gmail.com"
password = "jird vxus jfzo pyom"  # 16 digit pass key
# a. Create a file containing prime numbers from 2 to 100
with open("prime_numbers.txt", "w") as file:
    for num in range(2, 101):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            file.write(str(num) + "\n")

# b. Create the email
msg = EmailMessage()
msg["From"] = sender
msg["To"] = receiver
msg["Subject"] = "Prime Numbers"
msg.set_content("""Hi,
Please find the prime numbers from 2 to 100 attached.

Thanks & Regards,
Usha Medida
""")
# c. Attach the file
with open("prime_numbers.txt", "rb") as file:
    file_data = file.read()
msg.add_attachment(
    file_data,
    maintype="text",
    subtype="plain",
    filename="prime_numbers.txt"
)
# d. Send the email
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)
server.send_message(msg)
server.quit()
print("Mail sent successfully with attachment!")