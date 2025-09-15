__author__ = "Komalpreet Kaur"
__version__ = "1.0.0"

from department.department import Department
from student.student import Student 
from abc import ABC, abstractmethod 

class Course(ABC):

    def __init__(self, name: str, department:Department, credit_hours: int,
                 capacity)