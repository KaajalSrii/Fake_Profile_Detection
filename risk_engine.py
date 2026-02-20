from models import UserData

def calculate_risk(data: UserData):
    score = 0

    if data.login_attempts > 10:
        score += 30

    if data.messages_sent > 100:
        score += 25

    if data.account_age_minutes < 10:
        score += 20

    if data.ip_reuse_count > 3:
        score += 25

    return score
