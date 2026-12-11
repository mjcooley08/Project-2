from PyQt6.QtWidgets import *
from trivia_gui import *
import random
import csv

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        """
        This initializes the class. It sets up the class variables, like score,
        number of questions, points possible, etc.
        It also opens the trivia_questions.csv file, reads the questions, and saves everything to a dictionary.
        """
        super().__init__()
        self.setupUi(self)
        self.__score = 0
        self.__possible_points = 100
        self.__num_questions = 10
        self.__question_num = 0
        self.__question_file = (open('trivia_questions.csv', 'r', newline=''))
        self.__csv_reader = csv.DictReader(self.__question_file)
        self.__question_dict = {}
        for row in self.__csv_reader:
            question = row['Questions']
            answer = row['Date']
            self.__question_dict[question] = answer
        self.__question_file.close()
        self.__used_questions = []
        self.start_button.clicked.connect(lambda: self.start())
        self.submit_button.clicked.connect(lambda: self.submit())
        self.quit_button.clicked.connect(lambda: self.title())
        self.title_button.clicked.connect(lambda: self.title())
    def start(self) -> None:
        """
        This method sets the page to the question page.
        It also sets up the 1st question.
        """
        self.page_options.setCurrentWidget(self.question_page)
        self.__question_num = 1
        self.__question = random.choice(list(self.__question_dict.keys()))
        self.__q_answer = int(self.__question_dict[self.__question])
        self.question_text.setText(f'Question {self.__question_num}/{self.__num_questions}\n'
                                    f'{self.__question}')
    def submit(self) -> None:
        """
        This method takes in user input. If the user input is not a date, it gives an error message.
        If the user input is a date, it takes the answer and compares it to the correct one.
        The user gets a certain amount of points based on how close their answer was.
        It then changes the question. All questions are random and are not repeated,
        Once 10 questions have been answered, it takes the user to the end page and shows them their score.
        """
        answer = self.answer_input.text().strip()
        if len(answer) > 4:
            self.points_options.setCurrentWidget(self.not_date)
            return
        try:
            if len(answer) > 4:
                self.points_options.setCurrentWidget(self.not_date)
                raise ValueError #googled to see if I could raise an error inside a try/except block.
            answer = int(answer)
        except ValueError:
            self.points_options.setCurrentWidget(self.not_date)
            return
        else:
            self.answer_input.clear()
            self.points_options.setCurrentWidget(self.none)
            difference = abs(answer - self.__q_answer) #googled abs function.
            if answer == self.__q_answer:
                self.points_options.setCurrentWidget(self.ten_points)
                self.__score = self.__score + 10
            elif difference <= 10:
                self.points_options.setCurrentWidget(self.five_points)
                self.five_points_text.setText(f"That date is incorrect!\n"
                                             f"The correct date is {self.__q_answer}.\n"
                                             f"You still got 5 points, though!")
                self.__score = self.__score + 5
            elif difference <= 100:
                self.points_options.setCurrentWidget(self.one_point)
                self.one_point_text.setText(f"That date is incorrect!\n"
                                              f"The correct date is {self.__q_answer}.\n"
                                              f"You still got a point, though!")
                self.__score = self.__score + 1
            else:
                self.points_options.setCurrentWidget(self.wrong_answer)
                self.wrong_answer_text.setText(f"That date is incorrect!\n"
                                               f"The correct date is {self.__q_answer}.")
            self.__used_questions.append(self.__question)
            self.__question_num = self.__question_num + 1
            if self.__question_num <= self.__num_questions:
                while self.__question in self.__used_questions:
                    self.__question = random.choice(list(self.__question_dict.keys()))
                # self.__question = random.choice(list(self.__question_dict.keys()))
                self.__q_answer = int(self.__question_dict[self.__question])

                self.question_text.setText(f'Question {self.__question_num}/{self.__num_questions}\n'
                                            f'{self.__question}')
            else:
                self.page_options.setCurrentWidget(self.game_won)
                self.game_won_text.setText(f'CONGRATULATIONS!\n'
                                            f"You have finished the game!\n"
                                            f"You earned {self.__score} out of\n"
                                            f"{self.__possible_points} possible points!\n"
                                            f"Press the button to go\n"
                                            f"back to the title page!")
    def title(self) -> None:
        """
        This method takes the user back to the tile page.
        It clears all input on the question page, clears out already used questions, and sets the score to 0.
        """
        self.page_options.setCurrentWidget(self.title_page)
        self.points_options.setCurrentWidget(self.none)
        self.answer_input.clear()
        self.__score = 0
        self.__used_questions = []
'''
inheritance
'''