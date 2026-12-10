from PyQt6.QtWidgets import *
from trivia_gui import *
import random
import csv

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.__score = 0
        self.__possible_points = 100
        self.__num_questions = 10
        self.__question_num = 0
        self.__question_file = (open('trivia_questions.csv', 'r', newline=''))
        self.__csv_reader = csv.DictReader(self.__question_file)
        self.__question_list = []
        self.__answer_list = []
        for row in self.__csv_reader:
            self.__question_list.append(row['Questions'])
            self.__answer_list.append(row['Date'])
        self.__question_file.close()
        self.start_button.clicked.connect(lambda: self.start())
        self.submit_button.clicked.connect(lambda: self.submit())
        self.quit_button.clicked.connect(lambda: self.title())
        self.title_button.clicked.connect(lambda: self.title())
    def start(self):
        self.page_options.setCurrentWidget(self.question_page)
        self.__question_num = 1
        question_one = random.choice(self.__question_list)
        self.question_text.setText(f'Question {self.__question_num}/10\n'
                                    f'{question_one}')
    def submit(self):
        answer = self.answer_input.text()
        if answer.isdigit() == False or len(answer) > 4:
            self.points_options.setCurrentWidget(self.not_date)
            self.answer_input.clear()
            return #TODO Make this a try/except block
        int(answer)
        self.answer_input.clear()
        while question_num <= self.__num_questions:
            for row in self.__csv_reader:
                question = random.choice(self.__question_list)
                self.question_text.setText(f'Question {self.__question_num}/10\n'
                                           f'{question}')
                question_num += 1
        '''
        should save answer. compare it to answer in csv file. add certain # of points based on answer.
        show different text based on answer and number of points.
        should change the question. should be random.
        once 10 questions have been answered, go to end page. show score
        '''
    def title(self):
        self.page_options.setCurrentWidget(self.title_page)
        self.points_options.setCurrentWidget(self.none)
        self.answer_input.clear()
        self.__score = 0