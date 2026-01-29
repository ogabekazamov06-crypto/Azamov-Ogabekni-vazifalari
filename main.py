from abc import ABC, abstractmethod

class Exam(ABC):
    def __init__(self, student_name, exam_date):
        self.__student_name = student_name
        self.__exam_date = exam_date
    
    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, value):
        if 0 <= value <= 100:
            self.__score = value
        else:
            raise ValueError("Score must be between 0 and 100")

    @property
    def student_name(self):
        return self.__student_name

    @property
    def exam_date(self):
        return self.__exam_date
