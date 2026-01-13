# Animation Configuration Files

이 디렉토리에는 VCL 애니메이션의 설정 파일들이 있습니다.

## 사용 가능한 설정 파일

### `default.json` (기본 설정)
- **효과**: drop (빗방울)
- **설명**: 간단한 빗방울 효과가 무한히 계속됨
- **duration**: 999999초 (실질적으로 무한)
- **추천**: 깜박임 없는 부드러운 애니메이션을 원할 때

### `original.json` (아카이브)
- **효과**: 17개 전체 효과
- **설명**: 원래의 모든 애니메이션 효과 (shake 제외)
- **추천**: 다양한 효과를 모두 보고 싶을 때

## 설정 파일 형식

```json
{
  "name": "설정 이름",
  "description": "설정 설명",
  "text": "VCL",
  "fps": 30,
  "duration_per_effect": 5.0,
  "fonts": ["alpha"],
  "font_scale_factor": 1,
  "animation_sequence": [
    "rainbow_wave",
    "drop"
  ]
}
```

## 사용 가능한 애니메이션 효과

### 클래식 효과
- `rainbow_wave` - 무지개 파동
- `wave_motion` - 파도 움직임 (약간 흔들림)
- `pulse` - 맥박 효과
- `neon_glow` - 네온 글로우

### 동적 효과
- `bounce` - 튕기는 효과 (흔들림)
- `scan_line` - 스캔라인
- `spiral` - 나선 효과

### 분위기 효과
- `stars` - 별 반짝임 (깜박임 있음)
- `fire` - 불꽃 효과
- `drop` - 빗방울 (부드러움)
- `matrix_rain` - 매트릭스 레인

### 텍스트 효과
- `typewriter` - 타자기 효과
- `fade` - 페이드 인/아웃
- `color_wave` - 색상 파도
- `glitch` - 글리치 효과 (흔들림)

### 피날레
- `particle_explosion` - 입자 폭발
- `zoom` - 줌

### 부드러운 효과 (추가)
- `gradient_shift` - 그라데이션 이동
- `rotate_colors` - 색상 회전
- `slide` - 슬라이드
- `aurora` - 오로라
- `flow` - 흐름
- `shimmer` - 은은한 반짝임

## 커스텀 설정 만들기

1. `configs/` 디렉토리에 새 JSON 파일 생성
2. 위의 형식에 맞춰 설정 작성
3. `config.py`에서 `DEFAULT_CONFIG_FILE` 변경하거나
4. 프로그램 실행 시 설정 파일 경로 지정

## 예제: 부드러운 효과만 있는 설정

```json
{
  "name": "Smooth Effects Only",
  "description": "No shaking or flickering",
  "text": "VCL",
  "fps": 30,
  "duration_per_effect": 5.0,
  "fonts": ["alpha"],
  "font_scale_factor": 1,
  "animation_sequence": [
    "rainbow_wave",
    "drop",
    "gradient_shift",
    "aurora",
    "flow"
  ]
}
```

## 사용 가능한 폰트

- `alpha` - 가장 큰 slant 스타일 (67×21) - 기본값
- `slant` - 작고 깔끔한 slant (17×5)
- `big` - 큰 폰트 (23×6)
- `larry3d` - 3D 효과가 있는 slant (28×7)
- 기타 pyfiglet 폰트들 사용 가능
