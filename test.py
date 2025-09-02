import asyncio
from fastapi_mail import ConnectionConfig, FastMail, MessageSchema
from app.config import notificationSettings


fastemail =FastMail(ConnectionConfig(
    **notificationSettings.model_dump()

))

async def send_Email():
    try:
        await fastemail.send_message(
            message=MessageSchema(
                recipients=["s.naveenkumar0051312@gmail.com"],
                subject="Your Email Deliverd to Zenthegoen Team Please wait our conformation mail",
                body="Thanks to Register This app",
                subtype="plain"
            )
        )
        print("Email sended")
    except Exception as e:
        print("Error sending email:", e)

asyncio.run(send_Email())