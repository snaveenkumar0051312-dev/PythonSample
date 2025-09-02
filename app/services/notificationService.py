from typing import List
from fastapi import BackgroundTasks
from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType
from pydantic import EmailStr
from app.config import notificationSettings
from fastapi.templating import Jinja2Templates
from pathlib import Path

#set template dirctory
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates" / "email"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

class NotificationService:
    def __init__(self):
        self.fastemail = FastMail(
            ConnectionConfig(**notificationSettings.model_dump())
        )

    async def send_email( 
        self,
        recipient: List[EmailStr],
        subject: str,
        body: str,
    ):
        message = MessageSchema(
            recipients=recipient,
            subject=subject,
            body=body,
            subtype=MessageType.html
        )
        await self.fastemail.send_message(message)

    async def notify(self, role: str, recipient: List[EmailStr], context: dict, task:BackgroundTasks):
        role_template_map = {
            "subAdmin": ("subadmin.html", "Welcome Sub-Admin"),
            "seeker": ("seeker.html", "Welcome Seeker"),
            "practitioner": ("practitioner.html", "Welcome Practitioner"),
            "center": ("center.html", "Welcome Center"),
        }

        template_file, subject = role_template_map.get(role, ("default.html", "Welcome"))

        # Render template
        template = templates.get_template(template_file)
        body = template.render(**context)

        task.add_task(self.send_email, recipient, subject, body)