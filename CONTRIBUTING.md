# 기여 가이드 (간단 버전)

## 1) 브랜치 만들기
- main에서는 직접 작업하지 말고, 기능별 브랜치를 만듭니다.
```
git checkout -b feat/my-feature
```

## 2) 커밋 메시지 작성
- 한 일 한 가지 + 간단한 설명
  - 예) `feat: add csv export to hello.py`
  - 예) `fix: handle empty env value`

## 3) PR(Pull Request) 보내기
- 작업이 끝나면 원격으로 푸시(push)하고 PR을 생성합니다.
- 리뷰를 받고 수정 후 머지(merge)합니다.

## 4) 코드 스타일
- 파이썬: 가급적 PEP8을 따릅니다.
- 비밀값은 `.env` 대신 GitHub Secrets를 사용합니다.
