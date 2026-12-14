<a href="https://yurim6263.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <img src="./assets/banner-light.svg" width="100%" alt="이유림 · AI / 데이터 분석. 좋은 숫자보다, 믿을 수 있는 숫자를 만듭니다. 기술 14개와 프로젝트 6개를 잇는 관계도">
  </picture>
</a>

<p>
  <a href="https://yurim6263.github.io"><img src="https://img.shields.io/badge/Portfolio-yurim6263.github.io-4D7C0F?style=flat-square&logo=githubpages&logoColor=white" alt="포트폴리오 사이트"></a>
  <a href="https://yurim6263.github.io/assets/yurim-lee-ai-data-portfolio.pdf"><img src="https://img.shields.io/badge/PDF-%ED%86%B5%ED%95%A9%20%ED%8F%AC%ED%8A%B8%ED%8F%B4%EB%A6%AC%EC%98%A4%202026--12--14-4D7C0F?style=flat-square&logo=adobeacrobatreader&logoColor=white" alt="PDF 포트폴리오"></a>
  <a href="mailto:dbfla6263@naver.com"><img src="https://img.shields.io/badge/Naver-dbfla6263%40naver.com-03C75A?style=flat-square&logo=naver&logoColor=white" alt="메일 dbfla6263@naver.com"></a>
  <a href="mailto:yr50455148@gmail.com"><img src="https://img.shields.io/badge/Gmail-yr50455148%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="메일 yr50455148@gmail.com"></a>
</p>

모델 성능이 좋아 보이는 것과 실제로 믿을 수 있는 것은 다르다고 생각합니다. 전자공학 기반 신호 데이터 분석에서 시작해 시계열·머신러닝·딥러닝 모델링을 거쳤고, 평가가 낙관적으로 나오는 지점을 찾아 **검증 방식과 한계까지 함께 기록**해 왔습니다. 최근에는 FastAPI·PostgreSQL로 범위를 넓혀 AI 기능이 서비스로 이어지는 과정을 만들고 있습니다.

## 🛠️ 기술 스택

<table>
  <tr><td><b>AI · Data</b></td><td><img src="https://skillicons.dev/icons?i=py,pandas,numpy,sklearn" height="40" alt="Python, Pandas, NumPy, scikit-learn"><br>XGBoost · Time Series · Feature Engineering · ConvLSTM · Walk-forward Validation</td></tr>
  <tr><td><b>서비스 연결 (Backend · DB)</b></td><td><img src="https://skillicons.dev/icons?i=fastapi,postgres,mysql,supabase" height="40" alt="FastAPI, PostgreSQL, MySQL, Supabase"><br>REST API · RAG · LLM API</td></tr>
  <tr><td><b>Frontend · Runtime</b></td><td><img src="https://skillicons.dev/icons?i=react,nextjs,threejs,nodejs,ts,js,html,css,tailwind" height="40" alt="React, Next.js, three.js, Node.js, TypeScript, JavaScript, HTML, CSS, Tailwind CSS"><br>Solara</td></tr>
  <tr><td><b>Infra · Tools</b></td><td><img src="https://skillicons.dev/icons?i=git,github,linux,aws" height="40" alt="Git, GitHub, Linux, AWS"></td></tr>
</table>

## 💼 대표 프로젝트

| 프로젝트 | 구분 · 내 역할 | 핵심 결과 | 코드 |
|:--|:--|:--|:-:|
| [**Bearing RUL Prediction**](https://yurim6263.github.io/#bearing-rul) | 개인<br>피처 설계, 모델 비교, 검증 | Random split R² 0.998이 **Time-based split에서는 −15.01**. 낙관적 평가를 잡아내고 Walk-forward로 다시 검증(XGBoost 평균 RMSE 약 0.1049), 단일 trajectory라는 한계를 명시 | [GitHub](https://github.com/yurim6263/bearing_rul_prediction) |
| [**Five Weathers**](https://yurim6263.github.io/#five-weathers) | 팀 → 개인 확장<br>🏆 최종 프로젝트 최우수상<br>기상 전처리, 예측 모델, 시각화 | 직접 구현한 ConvLSTM이 지속성 기준선보다 평균 오차가 **18칸 중 18에서 낮지만 강한 비 탐지는 더 나쁨**. 구간이 겹치는 최적화 이득은 단정하지 않고 근거와 한계를 문서화 | [GitHub](https://github.com/yurim6263/UGV_simulation) |
| [**semi-ai · AI 운영 비서 "이브"**](https://yurim6263.github.io/#semi-ai) | 5인 팀 (조장)<br>데이터/ML: 가상 데이터 생성기, 실시간 데이터 흐름<br>[시연 영상 하이라이트](https://yurim6263.github.io/#semi-ai) | 같은 seed면 같은 결과를 내는 데이터 생성기로 팀의 DB·화면·AI 비서에 공급. 문서 근거 답변 정답 절 인용 **73/75**, DB 시험 **47/47**, 전 주소 호출 129건 서버 오류 0 (2026-10-25 기록) | [GitHub](https://github.com/Ion-Mill/VF-2) |

이름을 누르면 포트폴리오 사이트에서 문제와 해결 과정을 볼 수 있어요.

### 그 외 프로젝트

- [**segnal**](https://github.com/yurim6263/segnal) · K-뉴딜 해커톤 팀(AI·Data 담당): 연주기 냉각수 누수 확률 예측. 일 단위 백테스트 AUC 0.67(톤수 순 교체 0.52), 합성 데이터 기준임을 먼저 밝히고 한계를 기록
- [**JobFlow**](https://github.com/yurim6263/jobflow) · 개인: 채용공고를 지원 프로젝트로 관리하는 AI 기반 취업 준비 워크스페이스 (React · FastAPI · Supabase)
- [**Flow Calendar**](https://github.com/yurim6263/flowcalendar) · 개인, 직접 사용 중: 로컬 우선 Windows 데스크톱 캘린더 (PySide6 · SQLite)

## 🔬 연구 · 수상 · 교육

- **AI 기반 실시간 고장 판단 연구**: 스마트 그리드 고장 전류 분석(DFT 특징 추출 + ANN 분류) 참여, Raspberry Pi 데이터 수신·통신 담당
  - 🏆 한국전자통신학회 춘계종합학술대회 우수논문상 · 한국전자통신학회 논문지 게재
- **스마트 국방 데이터 분석 과정 6기** (2025.10 – 2026.04, 960시간): Python 데이터 분석, ML/DL, 시계열, 최종 팀 프로젝트 🏆 최우수상
- **LLM 기반 스마트팩토리 AI Assistant 개발 과정** (포스코 K-뉴딜 아카데미, 2026.07 – 2026.11, 560시간 수료): React · FastAPI · DB · LLM API · AWS/Linux
  - 🏆 교육 개인 우수상

## 🌱 지금 하는 것

- 🛠️ [mes-project](https://github.com/yurim6263/mes-project): 설비 데이터를 작업지시·자재 LOT와 연결해 불량을 역추적하는 미니 MES (진행 중)
- 🔧 Five Weathers를 FastAPI·PostgreSQL 기반으로 재구현하며 Backend·DB 영역 확장
