from pydantic import BaseModel

class UserData(BaseModel):
    email: str
    login_attempts: int
    messages_sent: int
    account_age_minutes: int
    ip_reuse_count: int
