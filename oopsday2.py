class Person:
    # class attributes
    name = "jeet"
    occupation = "ai developer"
    age = 19

    # method
    def info(self):
        print(f"{self.name} is a {self.occupation} and his age is {self.age}")


# creating objects outside the class
a = Person()
b = Person()
c = Person()

# assigning object-specific values
a.name = "jeet singh"
a.occupation = "ai developer"
a.age = 19

b.name = "ram"
b.occupation = "web developer"
b.age = 20

c.name = "shyam"
c.occupation = "app developer"
c.age = 21

# calling methods
a.info()
b.info()
c.info()

