class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.__occupation = occupation
        self.__higher_education = higher_education

    @property
    def occupation(self):
        return self.__occupation

    @property
    def higher_education(self):
        return self.__higher_education

    def introduce(self):
        education = "есть высшее образование" if self.higher_education else "нет высшего образования"
        print(f"Меня зовут {self.name}. Я работаю {self.occupation}. У меня {education}.")


class Classmate(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        education = "есть высшее образование" if self.higher_education else "нет высшего образования"
        print(f"Привет! Я {self.name}, учусь в группе {self.group_name}. "
              f"Моя профессия {self.occupation}. У меня {education}.")


class Friend(Person):
    def __init__(self, name, birth_date, occupation, higher_education, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        education = "есть высшее образование" if self.higher_education else "нет высшего образования"
        print(f"Это мой друг {self.name}. Он работает {self.occupation}. "
              f"Его хобби {self.hobby}. У него {education}.")


# объекты
classmate1 = Classmate("Айдар", "15.05.2004", "программист", True, "Python-23")
classmate2 = Classmate("Алина", "22.11.2002", "дизайнер", False, "Design-22")

friend1 = Friend("Максим", "03.08.1998", "инженер", True, "велосипед")
friend2 = Friend("Данил", "10.02.2000", "музыкант", False, "гитара")

classmate1.introduce()
classmate2.introduce()
friend1.introduce()
friend2.introduce()
a = 1