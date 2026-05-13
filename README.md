# Compare Lens

**글로벌 시장 분류와 사용자 지정 시장 반응을 비교하는 데이터 대시보드**

Compare Lens는 내장 글로벌 자산 데이터를 기반으로 현재 글로벌 시장 분류를 확인하고, 샘플 데이터 또는 사용자 CSV를 활용해 사용자 지정 시장·섹터·테마 반응을 글로벌 흐름과 비교하는 Streamlit 대시보드입니다.

---

## 주요 기능

- 글로벌 자산 데이터 기반 시장 분류
- 주식, 달러·환율, 금리, 변동성, 원자재 신호 요약
- 사용자 지정 시장 데이터 분석
- 샘플 데이터 기반 기능 체험
- CSV 업로드 및 컬럼 매핑
- 날짜·숫자 형식 검증
- 분석 활성화 / 비활성화 상태 표시
- 글로벌 대표지수 대비 사용자 지정 시장 상대 강도 비교
- 섹터·테마·스타일 내부 반응 비교
- 분석 규칙 및 조건 충족 여부 확인

---

## 대시보드 구성

### 1. 시장 요약

- Compare Lens 소개
- 분석 방식 선택
  - 글로벌 시장 흐름
  - 사용자 지정 시장 분석
- 현재 글로벌 시장 분류 요약
- 주요 인사이트와 미니 차트 제공

### 2. 글로벌 분석

- 글로벌 신호 요약
- 자산군별 흐름 확인
- 기간별 수익률 비교
- 현재 시장 분류 판단 근거 확인
- 보조 신호 확인

### 3. 사용자 지정 시장 분석

- 샘플 데이터로 기능 체험
- 사용자 CSV 업로드
- 분석 컬럼 매핑
- 데이터 검증 결과 확인
- 섹터·테마·스타일 반응 분석

### 4. 비교 분석

- 글로벌 시장 분류와 사용자 지정 시장 방향성 비교
- 글로벌 대표지수 대비 상대 강도 확인
- 비교 해석 제공
- 사용자 지정 시장 내부 반응 확인

### 5. 규칙 확인

- 대표 시장 분류 조건 충족률
- 보조 신호 조건 충족률
- 전체 조건 상세 확인
- 투자 추천 오해 방지 문구 확인

---

## 데이터 구성

### 내장 글로벌 데이터

경로:

```text
data/global_assets.csv
```

주요 컬럼:

```text
date
ticker
asset_name
asset_group
close
```

### 사용자 지정 시장 샘플 데이터

경로:

```text
sample_data/sample_uploaded_market.csv
```

주요 컬럼:

```text
date
ticker
indicator_name
close
market_region
analysis_group
sector
theme
style
indicator_type
```

샘플 데이터는 사용자가 별도의 CSV 파일을 준비하지 않아도 대시보드 기능을 체험할 수 있도록 제공되는 예시 데이터입니다.

---

## 실행 방법

### 1. 가상환경 생성

Windows PowerShell 기준:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Python 3.12가 설치되어 있다면 다음 방식을 권장합니다.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. 패키지 설치

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. 앱 실행

```powershell
python -m streamlit run app.py
```

---

## requirements

```txt
streamlit
pandas
numpy==1.26.4
plotly
```

Streamlit Cloud 배포 안정성을 위해 `runtime.txt`에서 Python 3.12 사용을 권장합니다.

```txt
python-3.12
```

---

## 파일 구조

```text
project/
├─ app.py
├─ README.md
├─ requirements.txt
├─ runtime.txt
├─ Skills.md
├─ data/
│  └─ global_assets.csv
├─ sample_data/
│  └─ sample_uploaded_market.csv
└─ scripts/
   └─ generate_demo_data.py
```

---

## Skills.md 기반 구현

본 대시보드는 `Skills.md`에 정의된 데이터 처리 및 분석 규칙을 기반으로 구현되었습니다.

반영된 주요 규칙은 다음과 같습니다.

- 데이터 입력 및 컬럼 매핑 규칙
- 날짜·숫자 형식 변환 규칙
- 관측치 수에 따른 분석 가능 범위 판단
- 글로벌 시장 분류 규칙
- 보조 신호 분리 규칙
- 사용자 지정 시장 분석 규칙
- 글로벌 흐름과 사용자 지정 시장 반응 비교 규칙
- 투자 추천 오해 방지 출력 제한 규칙

---

## 유의사항

본 대시보드는 시장 상태와 주요 신호를 요약하는 분석 도구입니다.

본 서비스는 매수·매도 추천, 목표가 제시, 수익률 예측, 투자 수익 보장을 제공하지 않습니다.

분석 결과는 사용자가 시장 흐름을 구조적으로 이해하기 위한 참고 정보이며, 실제 투자 판단은 사용자의 책임하에 이루어져야 합니다.
