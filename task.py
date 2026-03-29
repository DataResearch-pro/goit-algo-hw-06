from collections import UserDict


#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶


#Базовий клас для полів запису
class Field:
    def __init__(self, value: str):
        self.value = value

    def __str__(self):
        return str(self.value)


#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶


#Клас для зберігання імені контакту. Обов'язкове поле.
class Name(Field):
    def __init__(self, value: str):
        if not isinstance(value, str) or not value:
            raise ValueError("[ERROR] Ім'я невірного формату.")
        super().__init__(value)
        
        self.value = value


#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶


#Клас для зберігання номера телефону. Має валідацію формату (10 цифр).
class Phone(Field):
    def __init__(self, value: str):
        super().__init__(value)
        
        if len(value) == 10:
            self.number = value
        else:
            self.number = None


#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶


#Клас для зберігання інформації про контакт, включаючи ім'я та список телефонів
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def __eq__(self, other):
        return isinstance(other, Record) and self.name.value == other.name.value

    def __hash__(self):
        return hash(self.name.value)

# -----------------------------------------------------------------------------

    #Додавання телефонів
    def add_phone(self, num: str):
        phone = Phone(num)

        if phone.number is not None:
            self.phones.append(phone)
            print(f"Номер додано до контакту {self.name.value}")
        else:
            print(f"Помилка валідації.")

# -----------------------------------------------------------------------------

    #Видалення телефонів
    def delete_phone(self, num: str):
        flag = False
        
        for idx, item in enumerate(self.phones):
            if item.number == num:
                self.phones.remove(self.phones[idx])
                print(f"Номер видалено.")
                flag = True
                break

        if not flag:
            print(f"Номер {num} не знайдено.")

# -----------------------------------------------------------------------------

    #Редагування телефонів
    def edit_phone(self, old_num: str, new_num: str):
        flag = False
        
        for idx, item in enumerate(self.phones):
            if item.number == old_num:
                phone = Phone(new_num)

                if phone.number is not None:
                    self.phones[idx] = phone
                    print(f"Номер оновлено.")
                else:
                    print(f"Номер не оновлено. Помилка валідації.")

                flag = True
                break
            
        if not flag:
            print(f"Номер {old_num} не знайдено.")

# -----------------------------------------------------------------------------

    #Пошук телефону
    def find_phone(self, num: str) -> str:
        flag = False
        
        for item in self.phones:
            if item.number == num:
                show_phone = item.number
                flag = True
                break

        return show_phone if flag else f"Номер {num} не знайдено."
        
# -----------------------------------------------------------------------------

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.number for p in self.phones)}"
    

#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶


#Клас для зберігання та управління записами
class AddressBook(UserDict):
    def __setitem__(self, key, value):
        super().__setitem__(key, value)

    def __getitem__(self, key):
        if isinstance(key, str):
            for rec in self.data:
                if rec.name.value == key:
                    return rec
            raise KeyError(key)
        return super().__getitem__(key)
        
    def __contains__(self, key):
        if isinstance(key, str):
            return any(rec.name.value == key for rec in self.data)
        return super().__contains__(key)
    
    def __delitem__(self, key):
        if isinstance(key, str):
            for rec in self.data:
                if rec.name.value == key:
                    super().__delitem__(rec)
                    return
            raise KeyError(key)
        return super().__delitem__(key)

# -----------------------------------------------------------------------------

    # Додавання записів
    def add_record(self, rec: Record):
        key = rec
        value = rec.phones

        if key in self:
            print(f"Запис с таким ім'ям вже існує.")
            return

        self[key] = value
        print(f"[OK] '{key}' додано до книги контактів.")

# -----------------------------------------------------------------------------

    #Пошук записів за іменем
    def find(self, key: str) -> Record | None:
        if key not in self:
            print(f"[ERROR] '{key}' не знайдено.")
            return

        value = self[key]
        return value

# -----------------------------------------------------------------------------

    #Видалення записів за іменем
    def delete(self, key: str):
        if key not in self:
            print(f"[ERROR] '{key}' не знайдено.")
            return

        del self[key]
        print(f"[OK] Contact '{key}' видалено.")

# -----------------------------------------------------------------------------

    def __str__(self):
        show_data = ''.join([
            f"\nContact name: {key.name.value}\n\n" +
            ''.join(
                f"{idx:^4}|{item.number:^18}|\n"
                for idx, item in enumerate(value, start=1)
            )
            for key, value in self.items()
        ])
        return show_data
    

#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶


# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
print(book)

# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

# Видалення запису
book.delete("John")

print(book)
