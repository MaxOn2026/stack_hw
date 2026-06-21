import email
import smtplib
import imaplib
from email.MIMEText import MIMEText
from email.MIMEMultipart import MIMEMultipart


class GmailClient:
    def __init__(self, login: str, password: str):
        self.login = login
        self.password = password
        self.smtp_server = "smtp.gmail.com"
        self.imap_server = "imap.gmail.com"
        
    def send_mail(self, subject: str, recipients: list, message: str):
        msg = MIMEMultipart()
        msg['From'] = self.login
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(message))
        
        with smtplib.SMTP(self.smtp_server, 587) as server:
            
            # identify ourselves to smtp gmail client
            server.ehlo()
            # secure our email with tls encryption
            server.starttls()
            # re-identify ourselves as an encrypted connection
            server.ehlo()
            server.login(self.login, self.password)
            server.sendmail(self.login, ', '.join(recipients), msg.as_string())
            
            server.quit()
            #send end
            
    def recieve_mail(self, header: str = 'ALL'):
        with imaplib.IMAP4_SSL(self.imap_server) as mail:
            mail.login(self.login, self.password)
            mail.list()
            mail.select("inbox")
            criterion = '(HEADER Subject "%s")' % header
            data = mail.uid('search', '', criterion)
            assert data[0], 'There are no letters with current header'
            latest_email_uid = data[0].split()[-1]
            data = mail.uid('fetch', latest_email_uid, '(RFC822)')
            raw_email = data[0][1]
            email_message = email.message_from_string(raw_email)
            mail.logout()
            return email_message
        
        
if __name__ == "__main__":
    client = GmailClient(
        login='login@gmail.com',
        password='qwerty'
        )
    
    subject = 'Subject'
    recipients = ['vasya@email.com', 'petya@email.com']
    message = 'Message'
    if client.send_mail(subject, recipients, message):
        print("Письмо успешно отправлено")
        
        # Получение письма
        print("\nПолучение письма...")
        header = 'Subject'  # Можно указать конкретный заголовок или оставить None
        received_message = client.recieve_mail(header)
        
        if received_message:
            print(f"Получено письмо:\n{received_message}")
