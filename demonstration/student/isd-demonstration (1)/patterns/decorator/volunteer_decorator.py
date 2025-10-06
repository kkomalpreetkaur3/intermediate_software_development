__author__ = "Komalpreet Kaur"
__version__ = "1.0.0"

from patterns.decorator.student_decoratable import StudentDecoratable
class VolunteerDecorator(StudentDecorator):

    """
    Decorator apply to student object for student who participate in volunteer activities. 
    Student who volunteers receives gpa boost.
    """

    def grade_point_average(self) -> float:
        """
        Grade Point Average accessors
        Returns:
            float: The value of the grade point average with a boost applied
        """
        return super().grade_point_average + .25