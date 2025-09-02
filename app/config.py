from pydantic_settings import BaseSettings, SettingsConfigDict


_baseSettings =SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore"
    )

class DatabaseSetting(BaseSettings):
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "strong"
    POSTGRES_DB: str = "Zentheogen"

    model_config = _baseSettings

    @property
    def POSTGRES_URL(self):
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:"
            f"{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:"
            f"{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

class loginTokenSettings(BaseSettings):
    JWT_SECRET: str= "very-strong"
    JWT_ALGORITHM:str= "HS56"
    
    model_config = _baseSettings


class emailNotificationSettings(BaseSettings):
    MAIL_USERNAME: str="marimahadevan2006@gmail.com"
    MAIL_PASSWORD: str="jpdy vztr vmng tyun"
    MAIL_FROM: str="marimahadevan2006@gmail.com"
    MAIL_PORT: int=587
    MAIL_SERVER: str="smtp.gmail.com"
    MAIL_STARTTLS: bool = True
    MAIL_SSL_TLS: bool =False
    USE_CREDENTIALS: bool = True
    VALIDATE_CERTS: bool = True

    
    model_config = _baseSettings
   

settings = DatabaseSetting()
tokensettings = loginTokenSettings()
notificationSettings = emailNotificationSettings()

print(settings.POSTGRES_USER)
print(settings.POSTGRES_SERVER)
print(settings.POSTGRES_PASSWORD)
print(settings.POSTGRES_URL)


