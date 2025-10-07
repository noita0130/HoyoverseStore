# HoYoverse Config Switcher

이 프로그램은 **HoYoverse 게임의 `config.ini` 파일을 수정하여 결제 플랫폼을 변경**할 수 있는 간단한 도구입니다.  
지원 플랫폼: **Google / Epic / 공식 런처**

---

## 🧩 기능
- 게임 폴더 내 `config.ini` 파일을 자동 또는 수동으로 지정
- 버튼 클릭만으로 플랫폼 전환
- 기존 설정 자동 감지 및 수정

---

## 💡 사용 방법
1. 프로그램을 실행합니다.  
2. HoYoverse 게임 폴더 안의 **`config.ini`** 파일을 선택합니다.  
3. 변경하고 싶은 **결제 플랫폼(Google, Epic, 공식)** 을 클릭합니다.  
4. **[변경하기]** 버튼을 눌러 설정을 저장합니다.

선택한 경로는 실행파일과 같은 경로에 txt파일로 저장됩니다.

---

## ⚙️ 빌드 (선택 사항)
Python으로 exe를 만들고 싶다면 다음 명령어를 사용하세요:
```bash
pyinstaller --onefile main.py
