class Bulldog:
    breed='Dog'
    def __init__ (self,name,age):
        self.name=name
        self.age=age
ob1=Bulldog('John',6)
ob2=Bulldog('Joaizh',2)
print("{} is {} years old".format(ob1.name,ob1.age))
print("{} is {} years old".format(ob2.name,ob2.age))
print(ob1.breed)