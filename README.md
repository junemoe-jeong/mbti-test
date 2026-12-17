# 🧠 MBTI 성격 유형 검사 (공유용 웹앱)

친구들과 링크로 주고받는 **MBTI 간이 검사** 웹앱입니다.
이름(닉네임)을 넣고 20문항에 답하면, **이름과 결과가 담긴 1080×1350 결과 카드 이미지**를 만들어 저장·공유할 수 있습니다.

- 라이브: <https://junemoe-jeong.github.io/mbti-test/>
- 정적 파일만으로 동작합니다. 빌드 도구·외부 라이브러리·외부 폰트를 쓰지 않습니다.

## 기능

| 화면 | 내용 |
| --- | --- |
| 시작 | 이름 입력(1~12자) → `검사 시작하기`, 검사 링크 복사 |
| 검사 | 20문항(4지표 × 5문항), 진행률 바 `3 / 20`, `이전 문항` 되돌아가기 |
| 결과 | `{이름} 님의 MBTI는` + 유형 배지 + 별명·이모지·설명·강점·잘 맞는 유형, 4지표 퍼센트 막대 |
| 결과 카드 | HTML5 `<canvas>`로 1080×1350 PNG 직접 렌더링 → 미리보기 `<img>`, `결과 이미지 저장`, `이미지·결과 공유`(navigator.share), `검사 링크 복사`, `다시 하기` |

- 4지표(E/I·S/N·T/F·J/P)마다 **5문항(홀수)** 이라 동점이 나오지 않습니다.
- 16유형마다 포인트 컬러가 결과 화면과 결과 이미지에 함께 반영됩니다.
- 카카오톡 미리보기용 `images/og.jpg`(1200×630)와 OG/Twitter 메타태그가 들어 있습니다.

## 파일 구조

```
index.html          앱 전체(HTML + CSS + JS, 외부 의존성 없음)
images/og.jpg       링크 미리보기 이미지 (1200×630)
.nojekyll           GitHub Pages에서 Jekyll 처리 건너뛰기
tools/make_og.py    og.jpg 재생성 스크립트 (Pillow)
```

## 배포

`main` 브랜치 루트를 GitHub Pages로 배포합니다.

```bash
git clone https://github.com/junemoe-jeong/mbti-test.git
cd mbti-test
git add -A && git commit -m "..." && git push origin main
```

Pages 설정: Settings → Pages → Source: *Deploy from a branch* → `main` / `/ (root)`.

## 문항·유형 수정하기

`index.html` 안의 두 곳만 고치면 됩니다.

- `TYPES` — 16유형의 별명·이모지·색·설명·강점·잘 맞는 유형
- `BY_AXIS` — 지표별 5문항 (`dir: 1`이면 "매우 그렇다"가 E·S·T·J 쪽, `-1`이면 I·N·F·P 쪽)

채점은 선택지 0~3점을 지표별로 합산(0~15점)해 비율로 환산합니다. 문항 수를 홀수로 유지하면 동점이 나오지 않습니다.

## 참고

재미로 보는 간이 검사이며, 공식 MBTI® 검사나 심리 진단이 아닙니다.
개인정보를 수집·전송하지 않습니다(모든 계산과 이미지 생성은 브라우저 안에서 이루어집니다).
