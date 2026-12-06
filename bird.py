class Parrot:
    species='bird'
    def __init__ (self,name,age):
        self.name=name
        self.age=age
ob1=Parrot('Jake',67)
ob2=Parrot('Josh',21)
print("{} is {} years old".format(ob1.name,ob1.age))
print("{} is {} years old".format(ob2.name,ob2.age))
print(ob1.species)