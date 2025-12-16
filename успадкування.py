class Animal:
    def __init__(self, name)
        self.name = name

    def speak(self):
        print("some sound")

    def get_info(self):
        return f"Name: {self.name}"


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)
        self.age = age

    def speak(self):
        print("mau mau")

    def get_info(self):
        return super().get_info() + f'\nage: {self.age}'


class Dog(Animal):
    def speak(self):
        print("gav gav")

    def guard_house9(self):
        print(f"{self.name} start guard house!")





cat1 = Cat("murzik",10)
cat1.speak()
print(cat1.name)
print(cat1._protected_prop)
print(cat1.get_info())



dog1 = Dog("sharik")
dog1.speak()
dog1.guard_house9()


#class Cat:
 #   def __init__(self, age, name, color):
  #      self.__name = name
   #     self.__age = age
   #     self.__color = color

  #      @property
  #      def name(self):
   #         return self.__name

   #     @property
  #     def age(self):
        #    return self.__age

   #     @property
   #     def color(self):
   #         return self.__color

  #      @name.setter
  #      def name(self, value):
  #          self.__name = value

  #      @age.setter
   #     def age(self, value):
    #        self.__age = value

     #   @color.setter
    #    def color(self, value):
     #       self.__color = value


#class Dog:
  #  def __init__(self, name, age, color):
     #   self.__name = name
     #   self.__age = age
      #  self.__color = color

   # @property
    #def name(self):
     #   return self.__name



  #  @property
  #def age(self):
    #    return self.__age

#   @property
  #  def color(self):
     #   return self.__color


#class Cow:
  #  def __init__(self, name, age, color):
   #     self.__name = name
     #   self.__age = age
     #   self.__color = color

  #  @property
  #  def name(self):
   #     return self.__name

#    @property
 #   def age(self):
 #      return self.__age

  #  @property
 #   def color(self):
   #     return self.__color

class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height



class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

class Admin(User):
    def delete_user(self, user):
        print(user.username)

class Moderator(User):
    def ban_user(self, user):
        print(user.username)

class RegularUser(User):
    def comment(self, text):
        print(self.username, text)


class Mathtools:

    @staticmethod
    def add(a, b):
        return a + b

print(Mathtools.add(4, 5))


class User:
    def __init__(selfself,name,age):
        self.name = name
        if not User.is_valid_age(age)
            raise ValueError("Age must be positive")
        self.age = age

    @staticmethod
    def is_valid_age(age):
        return age > 0

user1 = User("John",20)
print(User.is_valid_age(-10))

class Validator:
    @staticmethod
    def is_email(text):
        return "@" in text and "." in text
