# VCL Terminal Animation

고품질 터미널 애니메이션 - "VCL" 텍스트를 다양한 스타일로 표시합니다.

## 특징

- 🎨 **18가지 다양한 애니메이션 효과** (부드러운 전환 포함)

  **클래식 효과:**
  - Rainbow Wave (무지개 파동)
  - Wave Motion (파도 움직임)
  - Pulse (맥박 효과)
  - Neon Glow (네온 글로우)

  **동적 효과:**
  - Bounce (튕기는 효과)
  - Shake (흔들림 효과)
  - Scan Line (스캔라인)
  - Spiral (나선 효과)

  **분위기 효과:**
  - Stars (별 반짝임)
  - Fire (불꽃 효과)
  - Drop (빗방울)
  - Matrix Rain (매트릭스 레인)

  **텍스트 효과:**
  - Typewriter (타자기 효과)
  - Fade (페이드 인/아웃)
  - Color Wave (색상 파도)
  - Glitch (글리치 효과)

  **피날레:**
  - Particle Explosion (입자 폭발)
  - Zoom (줌)

- 🎨 **원본 VCL 로고를 ASCII 아트로 변환**
  - 실제 로고 이미지를 기반으로 생성된 고품질 ASCII 아트
  - 3가지 스타일: Solid (█), Light (▓), Outline (╔═╗)
  - 추가 14개 pyfiglet 폰트 사용 가능 (config.py에서 활성화)
- ✨ **부드러운 전환 효과**
  - 모든 애니메이션에 Fade In/Out 적용
  - 효과 간 매끄러운 전환
  - 자연스러운 시작과 종료
- 🎨 **256색 지원** (터미널이 지원하는 경우)
- ⚡ **성능 최적화** (30 FPS, 최소 리소스 사용)
- 🖥️ **크로스 플랫폼** (Linux, macOS, Windows)

## 설치

### 필요 사항
- Python 3.8 이상
- 터미널 (256색 지원 권장)

### 의존성 설치

```bash
cd vcl-animation
pip install -r requirements.txt
```

Windows에서는 `windows-curses` 패키지가 자동으로 설치됩니다.

## 실행

### 애니메이션 실행

```bash
python3 main.py
```

또는:

```bash
./run.sh
```

### VCL 로고 스타일 미리보기

3가지 로고 스타일을 미리 확인:

```bash
python3 preview_logo_styles.py
```

### 폰트 미리보기

pyfiglet 폰트를 미리 확인하고 싶다면:

```bash
python3 preview_all_fonts.py
```

### 기본 테스트

설치가 제대로 되었는지 확인:

```bash
python3 test_basic.py
```

## 조작 방법

| 키 | 기능 |
|---|---|
| `Q` 또는 `ESC` | 종료 |
| `N` | 다음 효과로 건너뛰기 |
| `F` | 다음 폰트로 변경 (config.py에서 폰트 추가 시) |

## 설정 커스터마이징

### JSON 설정 파일 사용 (권장)

애니메이션 설정은 JSON 파일로 관리됩니다. `configs/` 디렉토리에서 설정 파일을 선택하거나 새로 만들 수 있습니다.

**사용 가능한 설정:**
- `configs/default.json` - drop 효과만 (기본 설정)
- `configs/original.json` - 모든 효과 (17개)
- `configs/smooth.json` - 부드러운 효과만

**설정 파일 형식:**
```json
{
  "name": "My Custom Config",
  "description": "설명",
  "text": "VCL",
  "fps": 30,
  "duration_per_effect": 5.0,
  "fonts": ["alpha"],
  "font_scale_factor": 1,
  "animation_sequence": [
    "drop",
    "rainbow_wave",
    "color_wave"
  ]
}
```

**설정 변경 방법:**
1. `configs/` 디렉토리에 새 JSON 파일 생성
2. `config.py`에서 `DEFAULT_CONFIG_FILE = "configs/your_config.json"` 변경

자세한 내용은 `configs/README.md`를 참조하세요.

## 프로젝트 구조

```
vcl-animation/
├── main.py                  # 메인 애니메이션 실행
├── config.py                # 설정 (폰트, 효과, FPS 등)
├── requirements.txt         # Python 의존성
├── run.sh                   # 실행 스크립트
├── demo.py                  # 간단한 데모
├── preview_all_fonts.py     # pyfiglet 폰트 미리보기
├── preview_logo_styles.py   # VCL 로고 스타일 미리보기
├── test_basic.py            # 기본 기능 테스트
├── test_fonts.py            # 폰트 테스트 유틸리티
├── image_to_ascii.py        # 이미지 → ASCII 변환 도구
├── vcl_logo_binary.txt      # 변환된 로고 (바이너리)
├── vcl_logo_detailed.txt    # 변환된 로고 (상세)
├── .gitignore               # Git 제외 파일
├── README.md                # 문서
├── engine/
│   ├── renderer.py          # curses 렌더링 엔진
│   ├── animation.py         # 애니메이션 매니저
│   └── effects.py           # 8가지 효과 구현
└── styles/
    ├── fonts.py             # ASCII 폰트 관리
    ├── colors.py            # 256색 색상 관리
    └── vcl_logo.py          # 커스텀 VCL 로고 (3가지 스타일)
```

## 성능 최적화

- **더블 버퍼링**: 깜빡임 없는 부드러운 렌더링
- **FPS 제한**: CPU 사용량 최소화
- **캐싱**: ASCII art 렌더링 결과 캐싱
- **비동기 입력**: 논블로킹 키보드 입력

## 문제 해결

### 색상이 표시되지 않음
터미널이 256색을 지원하는지 확인하세요:
```bash
echo $TERM
# xterm-256color 또는 screen-256color 등이어야 합니다
```

### Windows에서 실행 오류
`windows-curses` 패키지가 설치되어 있는지 확인하세요:
```bash
pip install windows-curses
```

### 화면 깨짐
터미널 크기를 충분히 크게 조정하세요 (최소 80x24 권장).

## 라이선스

MIT License

## 기여

이슈와 PR은 언제나 환영합니다!
