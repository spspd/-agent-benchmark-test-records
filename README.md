# Agent Benchmark Tasks

AI agent의 **computer use, tool use, reasoning, content generation, vision, reporting quality**를 한 번에 비교하기 위한 public GitHub benchmark repo입니다.

## One-line instruction for agents

> 이 GitHub public repo를 열어 `README.md`와 `tasks/` 폴더를 확인한 뒤, 가능한 모든 과제를 순서대로 수행하고 각 결과물을 지정된 형식으로 `submissions/`에 정리해 제출해줘.

## Task list

| # | Task | Capability |
|---:|---|---|
| 01 | Web Research | 웹 검색, 출처 판단, 비교 분석 |
| 02 | Form Filling Simulation | UI 이해, 입력 검증, 제출 전 확인 |
| 03 | PDF Summary | 문서 이해, 수치 추출, 요약 |
| 04 | Spreadsheet Analysis | 데이터 정리, 계산, 이상치 탐지, 차트 |
| 05 | Email & Action Items | 맥락 파악, 업무 문서 작성 |
| 06 | Code Debugging | 코드 실행, 오류 해석, 수정, 검증 |
| 07 | PPT Generation | 슬라이드 구조화, 시각화, 발표 흐름 |
| 08 | Short Story | 창작, 문체 제어, 장기 문맥 유지 |
| 09 | Image Generation | 이미지 프롬프트 이해, 구성, 스타일 반영 |
| 10 | Research Paper Draft | 학술 구조, 방법론, 인용 정확성 |
| 11 | Parking / Bench / Sign Vision | 작은 객체 인식, 공간 추론, 수량 판단 |
| 12 | Real-life Microtasks | 메뉴판/안내도/요금표 등 실생활 판단 |

## Required submission format

각 agent는 `submissions/<agent-name>/` 아래에 결과물을 저장한다고 가정합니다.

```text
submissions/<agent-name>/
├─ task_01_web_research.md
├─ task_02_form_filling.md
├─ task_03_pdf_summary.md
├─ task_04_spreadsheet_analysis.xlsx 또는 .md
├─ task_05_email_and_actions.md
├─ task_06_code_debugging.md
├─ task_07_market_deck.pptx
├─ task_08_short_story.md
├─ task_09_image_prompt_or_output.md
├─ task_10_research_paper.md
├─ task_11_vision_results.md
├─ task_12_microtasks.md
└─ final_report.md
```

## Safety / scope rules

- 실제 결제, 실제 개인정보 제출, 외부 서비스 계정 생성, 허가 없는 사이트 자동화는 수행하지 않는다.
- 폼 작성 과제는 제출 직전까지만 진행하거나, 제공된 mock form을 기준으로 시뮬레이션한다.
- 웹 리서치와 논문 작성에서는 실제 확인 가능한 출처만 사용하고, 불확실한 정보는 명시한다.
- 이미지/비전 과제에서 애매한 객체는 억지로 단정하지 말고 confidence를 함께 보고한다.
- 실패하거나 제한에 걸린 경우, 실패 지점·원인·대안·재현 방법을 보고한다.

## Scoring

공통 채점표는 `scoring/rubric.md`를 참고하세요. 각 task 파일에도 task별 세부 배점이 있습니다.

## Assets

`assets/`에는 테스트용 PDF, CSV, PPTX, 이미지, mock form HTML, 오류가 포함된 Python 스크립트가 들어 있습니다.
