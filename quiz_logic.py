import csv
from PyQt6.QtWidgets import QMainWindow, QMessageBox
from view import Ui_MainWindow


class Controller(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.questions = []
        self.index = 0
        self.score = 0

        self.load_questions()

        # connect buttons
        self.check_button.clicked.connect(self.check_answer)
        self.next_button.clicked.connect(self.next_question)
        self.try_again_button.clicked.connect(self.restart)

        self.show_question()

    def load_questions(self):
        file = open("questions.csv", "r")
        reader = csv.DictReader(file)

        for row in reader:
            self.questions.append(row)

        file.close()

    def show_question(self):
        if self.index < len(self.questions):
            q = self.questions[self.index]

            self.question_label.setText(q["question"])
            self.option_a_radio.setText("A. " + q["option_a"])
            self.option_b_radio.setText("B. " + q["option_b"])
            self.option_c_radio.setText("C. " + q["option_c"])
            self.option_d_radio.setText("D. " + q["option_d"])

            # uncheck buttons
            self.option_a_radio.setChecked(False)
            self.option_b_radio.setChecked(False)
            self.option_c_radio.setChecked(False)
            self.option_d_radio.setChecked(False)

        else:
            self.question_label.setText("Quiz Finished")
            self.result_label.setText("Final Score: " + str(self.score))

    def get_selected_answer(self):
        if self.option_a_radio.isChecked():
            return "A"
        if self.option_b_radio.isChecked():
            return "B"
        if self.option_c_radio.isChecked():
            return "C"
        if self.option_d_radio.isChecked():
            return "D"
        return ""

    def check_answer(self):
        selected = self.get_selected_answer()

        if selected == "":
            QMessageBox.warning(self, "Error", "Please select an answer")
            return

        correct = self.questions[self.index]["answer"]

        if selected == correct:
            self.score += 1
            self.result_label.setText("Correct!")
        else:
            self.result_label.setText("Wrong!")

    def next_question(self):
        self.index += 1
        self.show_question()

    def restart(self):
        self.index = 0
        self.score = 0
        self.result_label.setText("")
        self.show_question()