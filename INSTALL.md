# VCL Animation 설치 가이드

VCL Animation을 시스템 명령어로 설치하는 방법입니다.

## 자동 설치 (권장)

```bash
cd vcl-animation
./install.sh
```

4가지 설치 방법 중 선택할 수 있습니다:
1. **Alias 추가** (가장 간단, 권장)
2. ~/bin에 설치
3. /usr/local/bin에 설치 (sudo 필요)
4. 수동 설치 가이드 보기

## 방법 1: Alias (가장 간단) ⭐

**장점:**
- 설치/제거가 간단
- 권한 불필요
- 현재 사용자만 사용

**설치:**
```bash
echo 'alias vcl-animation="cd /mnt/c/Users/KimDaewon/Documents/repository/vcl-animation && python3 main.py"' >> ~/.bashrc
source ~/.bashrc
```

**사용:**
```bash
vcl-animation
```

**제거:**
```bash
# ~/.bashrc에서 해당 라인 삭제
sed -i '/alias vcl-animation=/d' ~/.bashrc
```

## 방법 2: ~/bin에 설치

**장점:**
- 개인 bin 디렉토리 활용
- PATH 관리가 깔끔

**설치:**
```bash
mkdir -p ~/bin

cat > ~/bin/vcl-animation << 'EOF'
#!/bin/bash
cd /mnt/c/Users/KimDaewon/Documents/repository/vcl-animation
python3 main.py "$@"
EOF

chmod +x ~/bin/vcl-animation

# PATH에 ~/bin 추가 (아직 없다면)
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

**사용:**
```bash
vcl-animation
```

**제거:**
```bash
rm ~/bin/vcl-animation
```

## 방법 3: /usr/local/bin에 설치 (시스템 전역)

**장점:**
- 모든 사용자가 사용 가능
- 표준 위치

**단점:**
- sudo 권한 필요

**설치:**
```bash
sudo tee /usr/local/bin/vcl-animation > /dev/null << 'EOF'
#!/bin/bash
cd /mnt/c/Users/KimDaewon/Documents/repository/vcl-animation
python3 main.py "$@"
EOF

sudo chmod +x /usr/local/bin/vcl-animation
```

**사용:**
```bash
vcl-animation
```

**제거:**
```bash
sudo rm /usr/local/bin/vcl-animation
```

## 방법 4: Python 패키지로 설치

**setup.py 생성 후:**
```bash
cd vcl-animation
pip install -e .
```

이 방법은 setup.py 파일이 필요합니다.

## 설치 확인

설치 후 확인:
```bash
which vcl-animation
vcl-animation --help  # (현재는 도움말 없음)
```

## 문제 해결

### "command not found" 오류
```bash
# PATH 확인
echo $PATH

# ~/.bashrc 리로드
source ~/.bashrc
```

### Python 의존성 오류
```bash
cd /mnt/c/Users/KimDaewon/Documents/repository/vcl-animation
pip install -r requirements.txt
```

## 추천 설치 방법

**개인 사용:** 방법 1 (Alias) 또는 방법 2 (~/bin)
**공유 사용:** 방법 3 (/usr/local/bin)

가장 간단한 방법은 **자동 설치 스크립트 실행**입니다:
```bash
./install.sh
```
