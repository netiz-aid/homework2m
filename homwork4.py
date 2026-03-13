class Contact():
    def __init__(self, name, phone_number):
       self.name = name
       self.phone_number = phone_number
    def validate_phone_number(self):
        if self.phone_number.isdigit() and len(self.phone_number) == 10:
            return True
        else:
            return False


class Contact_List():
    all_contacts = []
    @classmethod
    def add_contact(cls, name, phone_number):
        new_contact = Contact(name, phone_number)
        if new_contact.validate_phone_number():
            cls.all_contacts.append(new_contact)
        else:
            raise ValueError('Номер телефона далжен содержать ровно 10 цифр')


Contact_List.add_contact("Айдар", "1234567890")
Contact_List.add_contact("Азамат", "9876543210")

# выводим все контакты
for contact in Contact_List.all_contacts:
    print(contact.name, contact.phone_number)
