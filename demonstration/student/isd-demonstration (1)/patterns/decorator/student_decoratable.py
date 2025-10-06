__author__ = "Komalpreet Kaur"
__version__ = "1.0.0"

from abc import ABC,abstractmethod

class StudentDecoratable(ABC):
    """
    Inheritance to be applied to student class.
    Note: Add more abstract methods to support future decoprators as needed.
    """

    @abstractmethod
    def grade_point_average(self) -> float:
        pass