# SW2: My Classmates
from pyscript import display, document

def Classmates(e):
    class MC:
        def __init__(self, name, section, favorite_subject):
            self.name = name
            self.section = section
            self.favorite_subject = favorite_subject

        def introduce(self):
            return f'Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}.'
    
    document.getElementById("output").innerHTML = " "

    C1 = MC('Adrianna', 'Sapphire', 'TLE')
    C2 = MC('Neriza', 'Sapphire', 'SS')
    C3 = MC('Kelsey', 'Sapphire', 'PE')
    C4 = MC('Michaela', 'Sapphire', 'SS')
    C5 = MC('Sofie', 'Sapphire', 'SS')

    studentlist = [C1, C2, C3, C4, C5]

    for MC in studentlist:
        display(MC.introduce(), target='output')

def A_Class(e):
    class MC:
        def __init__(self, name, section, favorite_subject):
            self.name = name
            self.section = section
            self.favorite_subject = favorite_subject

        def introduce(self):
            return f'Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}.'
        
    document.getElementById("output1").innerHTML = " "
    
    name = document.getElementById("fname").value
    section = document.getElementById("sect").value
    favorite_subject = document.getElementById("fsub").value

    classmate = MC(name, section, favorite_subject)
    user = [classmate]

    for MC in user:
        display(MC.introduce(), target='output1')