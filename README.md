# GitHub Automation Project — Starter Kit

초보자용 템플릿입니다. 친구들과 함께 자동화 스크립트를 만들고, 깃허브 액션으로 자동 실행해볼 수 있어요.

## 시작하기 (아주 간단 버전)
1) 이 폴더를 깃허브 새 저장소(Repository)에 업로드합니다.
2) `scripts/hello.py`를 수정해서 여러분만의 자동화 코드로 바꿉니다.
3) 깃허브에서 **Actions** 탭을 열어 실행 결과를 확인해요.

## 로컬에서 실행
```bash
# (선택) 가상환경 만들기
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

# 의존성 설치 (현재 비어있어요)
pip install -r requirements.txt

# 스크립트 실행
python scripts/hello.py
```

## 깃허브 액션 (자동 실행) 동작
- **push** 또는 **PR**가 올라오면 스크립트를 실행합니다.
- 매일 자정(UTC)에도 한 번 실행합니다.
  - 한국 시간(KST) 09:00로 맞추려면 UTC-9 시간이 되도록 크론을 조정하세요.

## 폴더 구조
```
.github/workflows/run.yml  # 깃허브 액션 워크플로우
scripts/hello.py           # 예시 자동화 스크립트
requirements.txt           # 파이썬 의존성 목록 (비어있음)
.env.example               # 환경변수 예시 (민감정보는 여기에)
.gitignore                 # 커밋에서 빼야 하는 것들
LICENSE                    # MIT 라이선스
CONTRIBUTING.md            # 기여(협업) 가이드
README.md                  # 이 파일
```

## 안전 필수
- **절대 비밀번호/토큰을 커밋하지 마세요.** `.env` 파일을 쓰고, 레포에 올리지 않습니다.
- 깃허브 비밀값(Secrets)은 **Settings → Secrets and variables → Actions**에 등록하고, 코드에서는 `os.getenv("KEY")`로 불러요.
