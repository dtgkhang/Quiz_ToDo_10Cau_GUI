# Trắc nghiệm PyQt (10 câu) – GUI + Build .exe

## Chạy trực tiếp (dev)
- Cài môi trường: `pip install -r requirements.txt`
- Chạy: `python main.py`

## Đóng gói .exe (Windows)
Lưu ý: .exe chỉ đóng gói trên Windows (PyInstaller không cross-compile).
- Mở CMD/PowerShell tại thư mục dự án
- Chạy: `build_win.bat`
- File xuất ra: `dist/QuizPyQt.exe`

Nếu muốn chạy lệnh thủ công:
```
py -m pip install -U pip
py -m pip install -r requirements.txt
py -m PyInstaller --name QuizPyQt --onefile --noconsole --add-data "quiz_ui.ui;." main.py
```

## Đóng gói trên macOS (tạo file thực thi cho mac)
- Chạy: `./build_mac.sh`
- File xuất ra: `dist/QuizPyQt`

## Ghi chú kỹ thuật
- UI nằm trong `quiz_ui.ui` và được load runtime bằng `uic.loadUi`.
- Khi đóng gói, `quiz_ui.ui` được đính kèm qua `--add-data` và truy cập bằng `sys._MEIPASS`.
