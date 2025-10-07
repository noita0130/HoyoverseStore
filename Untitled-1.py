import tkinter as tk
from tkinter import filedialog, messagebox
import os

# ====== 설정 파일 경로 ======
CONFIG_TXT = os.path.join(os.path.dirname(__file__), "config_paths.txt")

# ====== config_paths.txt 읽기/쓰기 ======
def load_config_paths():
    paths = {"원신": "", "젠레스": "", "스타레일": ""}
    if os.path.exists(CONFIG_TXT):
        with open(CONFIG_TXT, "r", encoding="utf-8") as f:
            for line in f:
                for key in paths:
                    if line.strip().startswith(f"{key}="):
                        paths[key] = line.strip().split("=", 1)[1].strip()
    return paths

def save_config_paths(paths):
    with open(CONFIG_TXT, "w", encoding="utf-8") as f:
        for key in ["원신", "젠레스", "스타레일"]:
            f.write(f"{key}={paths.get(key,'')}\n")

# ====== 기본 경로 불러오기 ======
paths = load_config_paths()

# ====== 각 게임별 A/B/C 설정 값 ======
GAME_SETTINGS = {
    "원신": {
        "공식": ("0", "mihoyo"),
        "구글": ("6", "pcgoogle"),
        "에픽": ("3", "pcseaepic")
    },
    "젠레스": {
        "공식": ("0", "zzz_oversea_gw_pc"),
        "구글": ("6", "pcgoogle"),
        "에픽": ("3", "pcseaepic")
    },
    "스타레일": {
        "공식": ("0", "zzz_oversea_gw_pc"),
        "구글": ("6", "pcgoogle"),
        "에픽": ("3", "pcseaepic")
    }
}

# ====== config.ini 읽기 함수 (현재 설정 확인용) ======
def read_current_config(path):
    """config.ini에서 현재 sub_channel과 cps 값을 읽어옴"""
    if not path or not os.path.exists(path):
        return None, None
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        sub_channel = None
        cps = None
        for line in lines:
            stripped = line.strip()
            if stripped.lower().startswith("sub_channel="):
                sub_channel = stripped.split("=", 1)[1].strip()
            elif stripped.lower().startswith("cps="):
                cps = stripped.split("=", 1)[1].strip()
        
        return sub_channel, cps
    except:
        return None, None

def get_current_setting(path, game_key):
    """현재 설정이 A, B, C 중 어느 것인지 반환"""
    sub_channel, cps = read_current_config(path)
    if sub_channel is None or cps is None:
        return None
    
    for setting_key, (sub, cp) in GAME_SETTINGS[game_key].items():
        if sub_channel == sub and cps == cp:
            return setting_key
    return None

# ====== config.ini 수정 함수 ======
def update_config_text(path, sub_channel, cps):
    if not path or not os.path.exists(path):
        messagebox.showerror("오류", "config.ini 경로가 올바르지 않습니다.")
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        new_lines = []
        found_sub = False
        found_cps = False

        for line in lines:
            stripped = line.strip()
            if stripped.lower().startswith("sub_channel="):
                new_lines.append(f"sub_channel={sub_channel}\n")
                found_sub = True
            elif stripped.lower().startswith("cps="):
                new_lines.append(f"cps={cps}\n")
                found_cps = True
            else:
                new_lines.append(line)

        if not found_sub:
            new_lines.append(f"sub_channel={sub_channel}\n")
        if not found_cps:
            new_lines.append(f"cps={cps}\n")

        with open(path, "w", encoding="utf-8") as f:
            f.writelines(new_lines)

        messagebox.showinfo("완료", f"{os.path.basename(path)}\nsub_channel과 cps가 변경되었습니다.")
    except Exception as e:
        messagebox.showerror("오류", f"파일 수정 실패:\n{e}")

# ====== GUI ======
root = tk.Tk()
root.title("Config.ini 설정 변경기")
root.geometry("550x350")
root.minsize(550,350)
root.resizable(True,False)

game_vars = {}  # 읽기 전용 표시용 StringVar

def create_game_frame(parent, game_key):
    frame = tk.LabelFrame(parent, text=f"{game_key}", padx=10, pady=10)
    frame.pack(fill="x", padx=10, pady=5)

    # 경로 입력 프레임 (첫 번째 줄)
    path_frame = tk.Frame(frame)
    path_frame.pack(fill="x", pady=2)
    
    # 경로 표시 (읽기 전용)
    path_var = tk.StringVar(value=paths[game_key])
    game_vars[game_key] = path_var
    entry = tk.Entry(path_frame, textvariable=path_var, state="readonly")
    entry.pack(side="left", fill="x", expand=True, padx=5)  # expand=True 추가


    # 경로 선택 버튼
    def select_path():
        file_path = filedialog.askopenfilename(title=f"{game_key} config.ini 선택", filetypes=[("INI 파일", "*.ini")])
        if file_path:
            path_var.set(file_path)
            paths[game_key] = file_path
            save_config_paths(paths)
            # 경로 변경 시 현재 설정 다시 읽기
            update_radio_selection()

    tk.Button(path_frame, text="경로 선택", command=select_path, width=10).pack(side="left", padx=5)
    # 설정 버튼 프레임 (두 번째 줄)
    setting_frame = tk.Frame(frame)
    setting_frame.pack(fill="x", pady=5)
    
    # 라디오 버튼용 변수
    radio_var = tk.StringVar(value="A")
    
    # 현재 설정 읽어서 라디오 버튼 선택
    def update_radio_selection():
        current = get_current_setting(paths[game_key], game_key)
        if current:
            radio_var.set(current)
    
    # 초기 설정 읽기
    update_radio_selection()
    
    # 라디오 버튼 3개
    for k in ["공식","구글","에픽"]:
        tk.Radiobutton(setting_frame, text=k, variable=radio_var, value=k).pack(side="left", padx=5)
    
    # 변경하기 버튼
    def apply_setting():
        selected = radio_var.get()
        sub_channel, cps = GAME_SETTINGS[game_key][selected]
        update_config_text(paths[game_key], sub_channel, cps)
        update_radio_selection()  # 변경 후 다시 확인
    
    tk.Button(setting_frame, text="변경하기", command=apply_setting, width=12).pack(side="left", padx=10)

# 게임 프레임 생성
for g in ["원신", "젠레스", "스타레일"]:
    create_game_frame(root, g)

root.mainloop()