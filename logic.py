from PyQt6.QtWidgets import *
from trivia_gui import *
import random

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.__score = 0
        self.__possible_points = 100
        self.start_button.clicked.connect(lambda: self.start())
        self.submit_button.clicked.connect(lambda: self.submit())
        self.quit_button.clicked.connect(lambda: self.title())
        self.title_button.clicked.connect(lambda: self.title())
    def start(self):
        self.page_options.setCurrentWidget(self.question_page)
        '''
        should take player to question page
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
        should set score to 0. 
        '''
