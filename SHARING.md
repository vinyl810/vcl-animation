# VCL Animation - 공유 및 설치 가이드

다른 컴퓨터에서 VCL Animation을 설치하고 실행하는 방법입니다.

## 🚀 방법 1: Git + pip 설치 (권장)

### 1단계: GitHub에 업로드

```bash
cd vcl-animation
git init
git add .
git commit -m "Initial commit: VCL Animation with Synthwave effects"

# GitHub에서 새 레포지토리 생성 후
git remote add origin https://github.com/yourusername/vcl-animation.git
git push -u origin main
```

### 2단계: 다른 컴퓨터에서 설치

```bash
# Git에서 직접 설치
pip install git+https://github.com/yourusername/vcl-animation.git

# 또는 클론 후 설치
git clone https://github.com/yourusername/vcl-animation.git
cd vcl-animation
pip install .
```

### 3단계: 실행

```bash
vcl-animation
```

끝! 어디서든 `vcl-animation` 명령어로 실행 가능합니다.

---

## 📦 방법 2: ZIP 파일로 공유

### 공유하는 사람:

```bash
cd vcl-animation
zip -r vcl-animation.zip . -x "*.pyc" -x "__pycache__/*" -x ".git/*"
```

### 받는 사람:

```bash
# 1. ZIP 압축 해제
unzip vcl-animation.zip
cd vcl-animation

# 2. 설치
pip install .

# 3. 실행
vcl-animation
```

---

## 💾 방법 3: 로컬 개발 모드 설치

개발하면서 바로 테스트하고 싶다면:

```bash
cd vcl-animation
pip install -e .
```

**장점:**
- 코드 수정 시 재설치 불필요
- 개발에 최적화

---

## 🌐 설치 확인

```bash
# 설치 확인
which vcl-animation

# 버전 확인 (pip로 설치 시)
pip show vcl-animation

# 실행
vcl-animation
```

---

## 📋 요구 사항

### 모든 플랫폼:
- Python 3.8 이상
- pip

### Windows 추가 요구사항:
```bash
pip install windows-curses
```

### 설치 시 자동으로 설치되는 패키지:
- pyfiglet
- windows-curses (Windows만)

---

## 🎨 설정 커스터마이징

설치 후 설정 파일 위치:
```bash
# Python 패키지 위치 찾기
python3 -c "import vcl_main; import os; print(os.path.dirname(vcl_main.__file__))"

# 설정 파일 확인
cd $(python3 -c "import vcl_main; import os; print(os.path.dirname(vcl_main.__file__))")
ls configs/
```

또는 원본 디렉토리에서 설정 수정 후 재설치:
```bash
cd vcl-animation
# configs/ 수정
pip install --upgrade --force-reinstall .
```

---

## 🗑️ 제거

```bash
pip uninstall vcl-animation
```

---

## 🔧 문제 해결

### "vcl-animation: command not found"

PATH 확인:
```bash
python3 -m site --user-base
export PATH="$(python3 -m site --user-base)/bin:$PATH"

# 영구 적용 (~/.bashrc에 추가)
echo 'export PATH="$(python3 -m site --user-base)/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### Windows에서 실행 오류

```bash
pip install windows-curses
```

### Import 오류

```bash
pip install --upgrade pip
pip install --force-reinstall pyfiglet
```

---

## 📤 공유 체크리스트

배포 전 확인사항:

- [ ] .gitignore 파일 생성 (추천)
- [ ] README.md 업데이트
- [ ] LICENSE 파일 추가 (MIT 권장)
- [ ] requirements.txt 확인
- [ ] setup.py의 URL 업데이트
- [ ] 테스트: `pip install .` 성공 확인
- [ ] 테스트: `vcl-animation` 명령어 작동 확인

---

## 🎯 빠른 시작 (받는 사람용)

```bash
# GitHub에서 설치 (URL은 실제 URL로 변경)
pip install git+https://github.com/yourusername/vcl-animation.git

# 실행
vcl-animation

# 즐기세요! 🌧️✨
```

---

## 💡 팁

**개발자용:**
```bash
pip install -e .  # 개발 모드
```

**일반 사용자용:**
```bash
pip install git+https://...  # 직접 설치
```

**회사/팀 내부 공유:**
```bash
# 내부 서버에 호스팅
python3 -m http.server 8000
# 다른 컴퓨터: pip install http://server-ip:8000/vcl-animation.tar.gz
```
