import os
from datetime import datetime, timezone

def main():
    name = os.getenv("YOUR_NAME", "friend")
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S %Z")
    print(f"[hello.py] Hello, {name}!")
    print(f"[hello.py] Current time (UTC): {now_utc}")
    # 여기에 여러분의 자동화 로직을 넣어보세요!
    # 예: 파일 정리, API 호출, 데이터 가공 등

if __name__ == "__main__":
    main()
