from PyQt6.QtWidgets import *
from trivia_gui import *
import random

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.__score = 0
        self.start_button.clicked.connect(lambda: self.start)
        self.submit_answer_button.clicked.connect(lambda: self.submit())
        self.title_page_button.clicked.connect(lambda: self.title())
    def start(self):
        pass
        '''
        should take player to question page
        set score to zero.
        '''
    def submit(self):
        pass
        '''
        should save answer. compare it to answer in csv file. add certain # of points based on answer.
        show different text based on answer and number of points.
        should change the question. should be random.
        once 10 questions have been answered, go to end page.
        '''
    def title(self):
        pass
        '''
        should take player to title page.
        '''
