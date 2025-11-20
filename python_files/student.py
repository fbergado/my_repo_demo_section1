class Student:
    def __init__(self, fname, lname, id, energy_level):
        self.fname = fname
        self.lname = lname
        self.id = id
        self.energy_level = energy_level

    def __str__(self):
        return f"{self.lname}:{self.id}"
    
    def greeting(self):
        return f"hello {fname}"
    
    def take_exam(self, amount):
         self.energy_level -= amount
    
    def get_energy_level(self):
        return self.balance
