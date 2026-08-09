import os
from datetime import date, datetime
from zoneinfo import ZoneInfo

from requests_oauthlib import OAuth1Session

START = date(2025, 12, 27)  # 與 index.html 的起算日一致
TIMEZONE = "Asia/Taipei"    # 想改成日本時間就換成 "Asia/Tokyo"


def main():
    today = datetime.now(ZoneInfo(TIMEZONE)).date()
    days = max(0, (today - START).days)
    text = f"かなたん禁断症状 DAY {days}"

    session = OAuth1Session(
        os.environ["X_API_KEY"],
        client_secret=os.environ["X_API_SECRET"],
        resource_owner_key=os.environ["X_ACCESS_TOKEN"],
        resource_owner_secret=os.environ["X_ACCESS_TOKEN_SECRET"],
    )
    resp = session.post("https://api.x.com/2/tweets", json={"text": text})
    print(resp.status_code, resp.text)
    resp.raise_for_status()


if __name__ == "__main__":
    main()
