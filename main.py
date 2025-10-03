# // main.py
from PyQt6 import QtWidgets, uic
import sys
import os
from PyQt6.QtWidgets import QMessageBox

questions = [
    {
        "question": "Module nào sau đây của thư viện PyQt được sử dụng để tạo các thành phần giao diện?",
        "choices": ["PyQtGUI", "PyQtWidgets", "PyQtUI", "PyQtWidget"],
        "answer": "B"
    },
    {
        "question": "Trong PyQt, mục đích của lớp QMainWindow là gì?",
        "choices": ["Xử lý kết nối dữ liệu.", "Cửa sổ chính của ứng dụng.", "Định nghĩa mô hình dữ liệu.", "Cài đặt kết nối mạng."],
        "answer": "B"
    },
    {
        "question": "Nhiệm vụ của QVBoxLayout và QHBoxLayout là gì?",
        "choices": ["Xác định layout của dữ liệu bảng.", "Sắp xếp layout các widget trong một hộp theo chiều ngang hoặc dọc.", "Xử lý sự kiện nhập dữ liệu từ người dùng.", "Tạo dáng cho các thành phần giao diện."],
        "answer": "B"
    },
    {
        "question": "Khi nhấn một nút trong PyQt thì sẽ tạo ra tín hiệu (signal) nào?",
        "choices": ["clicked", "pressed", "activated", "triggered"],
        "answer": "A"
    },
    {
        "question": "Phương thức nào sau đây có tác dụng hiển thị cửa sổ thông báo trong PyQt?",
        "choices": ["QMessageBox.showMessage()", "MessageBox.displayBox()", "MessageBox.show()", "QMessageBox.information()"],
        "answer": "D"
    },
    {
        "question": "Câu lệnh nào sau đây giúp kết nối sự kiện nhấn nút đến một hàm?",
        "choices": ["button.connect(my_function)", "button.clicked.connect(my_function)", "button.onClick(my_function)", "myFunction.connect(button.clicked)"],
        "answer": "B"
    },
    {
        "question": "Phương thức nào chạy vòng lặp chính trong PyQt6?",
        "choices": ["startEventLoop()", "exec_()", "exec()", "mainLoop()"],
        "answer": "C"
    },
    {
        "question": "Tín hiệu được phát đi khi sự kiện xảy ra, chỗ giữ sẽ phản hồi lại sự kiện đó?",
        "choices": ["Đúng", "Sai", "Không rõ", "Cả hai"],
        "answer": "A"
    },
    {
        "question": "QPushButton:hover { background-color: lightblue; } có nghĩa là gì?",
        "choices": ["Thay đổi màu nền của nút nhấn sang lightblue.", "Đổi kiểu dáng nút khi chuột di vào.", "Thêm hiệu ứng đổ bóng cho nút.", "Không làm gì cả."],
        "answer": "B"
    },
    {
        "question": "Đáp án nào dưới đây là một kiểu tín hiệu trong PyQt?",
        "choices": ["TextVisible()", "TextChanged()", "WidgetVisible()", "WindowClosed()"],
        "answer": "B"
    }
]

class QuizApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        ui_path = os.path.join(getattr(sys, '_MEIPASS', '.'), "quiz_ui.ui")
        uic.loadUi(ui_path, self)
        self.submit_btn.clicked.connect(self.check_result)
        self.button_groups = []
        self.setup_questions()

    def setup_questions(self):
        for i in range(10):
            # Set question label text if present
            q_label = self.findChild(QtWidgets.QLabel, f"q{i+1}_label")
            if q_label is not None:
                q_label.setText(questions[i]["question"])

            group = QtWidgets.QButtonGroup(self)
            for j in range(4):
                radio_btn = self.findChild(QtWidgets.QRadioButton, f"q{i+1}_opt{j+1}")
                if radio_btn is not None:
                    # Populate option text from questions list
                    radio_btn.setText(questions[i]["choices"][j])
                    group.addButton(radio_btn, j)
            self.button_groups.append(group)

    def check_result(self):
        score = 0
        unanswered = 0

        for i, group in enumerate(self.button_groups):
            selected = group.checkedId()
            if selected == -1:
                unanswered += 1
            else:
                selected_letter = chr(65 + selected)
                if selected_letter == questions[i]["answer"]:
                    score += 1

        if unanswered > 0:
            QMessageBox.warning(self, "Chưa hoàn tất", f"Vui lòng làm hết tất cả các câu hỏi. Còn {unanswered} câu chưa chọn.")
        else:
            QMessageBox.information(self, "Kết quả", f"🎉 Bạn đúng {score}/10 câu!\nĐiểm: {score}/10")

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = QuizApp()
    window.setWindowTitle("🧠 Trắc nghiệm PyQt")
    window.show()
    sys.exit(app.exec())
