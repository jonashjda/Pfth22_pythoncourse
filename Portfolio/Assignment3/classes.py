"""
Title: Assignment 3 - OOP
Author: Jonas Hjøllund Davidsen
Date: 07/11-2022

This script contain 4 classees:
1. Person
2. StoreEmployee
3. Student
4. StudentAndEmployee

All classes are examples of myself in different contexts (more information in README.md)
"""

class Person:
    def __init__(self, name, age=None, sex=None):
        self.name = name
        self.age = age
        self.sex = sex


class StoreEmployee(Person):
    def __init__(self, workplace, job_title, department, hourly_wage, **kwarp):
        super().__init__(**kwarp)
        self.workplace = workplace
        self.job_title = job_title
        self.department = department
        self.hourly_wage = hourly_wage
        self.hours_worked = 0
        self.to_receive = 0
    
    def workShift(self, duration):
        """A function which allows the 'StoreEmployee'-object to work a shift
        It recalculates the 'hours_worked' variable by adding the duration of the shift to it

        Args:
            duration (int): The duration of the shif worked
        """
        self.hours_worked = self.hours_worked + duration
        print(f'{self.name} worked a {duration} hour shift')
        
    def receivePaycheck(self):
        """A function which allows the object to receive their paycheck:
        - Redefines the 'to_receive' variable by multiplying the 'hours_worked' and 'hourly_wage' variables.
        - Prints how much the object is to get paid for the amount of hours that they have worked
        """
        self.to_receive = self.hours_worked * self.hourly_wage
        print(f'{self.name} is to get paid {self.to_receive} DKK for {self.hours_worked} hours of work')


class Student(Person):
    def __init__(self, study_program, **kwarp):
        super().__init__(**kwarp)
        self.study_program = study_program
    
    def study(self, duration, intensity, course):
        """Allows the student to study for a certai course, with a certain intensity, for a certain duration.

        Args:
            duration (int): The duration of the study-session
            intensity (str): The intensity of the study-session
            course (str): The course in which the student is studying
        """
        print(f'{self.study_program}-student {self.name} has studied {intensity} for {duration} hours. He studied for the {course}-course')


class StudentAndEmployee(Person):
    """This class is a mix of the two previous ones as to avoid multiple inheritance.
    Therefore, the functions in this class are the same ones as in the two previous classes
    """
    def __init__(self, workplace, job_title, department, hourly_wage, study_program, **kwarp):
        super().__init__(**kwarp)
        self.workplace = workplace
        self.job_title = job_title
        self.department = department
        self.hourly_wage = hourly_wage
        self.hours_worked = 0
        self.to_receive = 0
        self.study_program = study_program

    def workShift(self, duration):
        self.hours_worked = self.hours_worked + duration
        print(f'{self.name} worked a {duration} hour shift')
        
    def receivePaycheck(self):
        self.to_receive = self.hours_worked * self.hourly_wage
        print(f'{self.name} is to get paid {self.to_receive} DKK for {self.hours_worked} hours of work')

    def study(self, duration, intensity, course):
        print(f'{self.study_program}-student {self.name} has studied {intensity} for {duration} hours. He studied for the {course}-course')


def main(): # The main function of the script
    # An object is instantiated
    jhd = StudentAndEmployee(
        name='Jonas', 
        age=20, 
        sex='Male', 
        workplace='Bilka',
        job_title='Sales Assistant', 
        department='Home & Living', 
        hourly_wage=125,
        study_program="IVK English" 
        )

    # A string with information about the object
    print(f'{jhd.name} is a {jhd.age} year old {jhd.sex} who works as a {jhd.job_title} in the {jhd.department} department at {jhd.workplace}')
    
    # The functions of the object are tested with different values passed to them
    # Work-related functions
    jhd.workShift(6)
    jhd.workShift(8)
    jhd.workShift(5)
    jhd.receivePaycheck()
    
    #Student-related function
    jhd.study(2, "intensely", "Pfth22")

if __name__ == '__main__':
    main()