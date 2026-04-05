from collections import UserDict
from functools import wraps


#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶

def validator(idx=0, *, typemode=(1, 1), contains=0, obj=None, variable=None):
    '''
    Validation arg (type & contains)

    ● idx - index for argument

    ● obj - class obj

    ● typemode - type validation
        typemode[0] - activate:
                        - value=1 (for type - str)
                        - value=2 (for type - class obj)
        typemode[1] - output:
                        - value=1 (raise)
                        - value=other (return None)

    ● contains - checking a value in the collection
        contains[0] - activate:
                        - value=1 (for UserDict)
                        - value=2 (for self.phones)
        contains[1] - output:
                        - value=1 (raise)
                        - value=other (return None)
    '''

    def decorator(func):
        """ Декоратор валідує дві основні умови: тип даних та наявність аргументу у колекції """
        @wraps(func)
        def wrapper(self, *args, **kw):
            item    = args[idx]
            t       = ([*typemode] if isinstance(typemode, tuple) else [typemode]) + [0, 0]
            c       = ([*contains] if isinstance(contains, tuple) else [contains]) + [0, 0]
            
            # Нормалізовані параметри
            params  = {
                'typemode': (t[0], t[1]), 
                'contains': (c[0], c[1])
            }

            # Тригери валідації
            FLAG_TYPE, FLAG_CONTAINS = None, None
        
        # ======================================================================

            # Валідація типу даних
            if params["typemode"][0] == 1:
                FLAG_TYPE = not isinstance(item, str)
            elif params["typemode"][0] == 2:
                FLAG_TYPE = not isinstance(item, obj)

        # ----------------------------------------------------------------------

            # Перевірка параметрів та повернення результату
            if FLAG_TYPE or not item:
                match params:
                    case {'typemode': (_, 1)}:
                        raise TypeError(f"[ERROR] Аргумент {item} невірного типу або формату.")
                    case {'typemode': (_, _)}:
                        return variable
                    
        # ======================================================================
    
            # Валідація колекції та елементів
            if params["contains"][0] == 1:
                FLAG_CONTAINS = item not in self
            elif params["contains"][0] == 2:
                FLAG_CONTAINS = Phone(item) not in self.phones

        # ----------------------------------------------------------------------

            # Перевірка параметрів та повернення результату
            if FLAG_CONTAINS:                        
                match params:
                    case {'contains': (_, 1)}:
                        raise ValueError(f"[ERROR] Аргумент {item} не існує.")
                    case {'contains': (_, _)}:
                        return variable
        
        # ======================================================================

            return func(self, *args, **kw)
        return wrapper
    return decorator

#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶

#Базовий клас для полів запису
class Field:
    def __init__(self, value: str):
        self.value = value

    def __eq__(self, other):
        return isinstance(other, Field) and self.value == other.value

    def __hash__(self):
        return hash(self.value)
    
    def __str__(self):
        return str(self.value)

#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶

#Клас для зберігання імені контакту. Обов'язкове поле.
class Name(Field):
    @validator(typemode=(1, 1), contains=0)
    def __init__(self, value: str):
        super().__init__(value)

#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶

#Клас для зберігання номера телефону. Має валідацію формату (10 цифр).
class Phone(Field):
    @validator(typemode=(1, 1), contains=0)
    def __init__(self, value: str):
        if not len(value) == 10 or not value.isdigit():
            raise ValueError(f"[ERROR] Номер {value} невірного формату.")
        super().__init__(value)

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
        self.phones.append(Phone(num))

# -----------------------------------------------------------------------------

    @validator(typemode=0, contains=(2, 1))
    #Видалення телефонів
    def remove_phone(self, num: str):
        self.phones.remove(Phone(num))

# -----------------------------------------------------------------------------

    @validator(typemode=0, contains=(2, 1))
    #Редагування телефонів
    def edit_phone(self, old_num: str, new_num: str):
        self.phones[self.phones.index(Phone(old_num))] = Phone(new_num)
                                                                                                                                                            
# -----------------------------------------------------------------------------

    @validator(typemode=0, contains=(2, 0))
    #Пошук телефону
    def find_phone(self, num: str) -> Phone | None:  
        return Phone(num)
             
# -----------------------------------------------------------------------------

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"
    
#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶

#Клас для зберігання та управління записами
class AddressBook(UserDict):

# -----------------------------------------------------------------------------
    
    @validator(typemode=(2, 1), obj=Record, contains=0)
    # Додавання записів
    def add_record(self, rec: Record):
        self[rec.name.value] = rec

# -----------------------------------------------------------------------------

    @validator(typemode=(1, 1), contains=(1, 1))
    #Пошук записів за іменем
    def find(self, key: str) -> Record:
        return self[key]

# -----------------------------------------------------------------------------

    @validator(typemode=(1, 1), contains=(1, 1))
    #Видалення записів за іменем
    def delete(self, key: str):
        del self[key]

# -----------------------------------------------------------------------------

    def __str__(self):
        show_data = ''.join([
            f"\nContact name: {key}\n\n" +
            ''.join(
                f"{idx:^4}|{item.value:^18}|\n"
                for idx, item in enumerate(value.phones, start=1)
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

# Створення запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")

# Додавання запису до адресної книги
book.add_record(john_record)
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

# Видалення телефону
john.remove_phone("1112223333")
print(john)

# Видалення запису
book.delete("John")


print(book)
