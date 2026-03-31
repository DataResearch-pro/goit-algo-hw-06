from collections import UserDict
from functools import wraps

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
    def __init__(self, value: str):
        if not isinstance(value, str) or not value:
            raise ValueError("[ERROR] Ім'я невірного формату.")
        super().__init__(value)
        self.value = value

#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶

#Клас для зберігання номера телефону. Має валідацію формату (10 цифр).
class Phone(Field):
    def __init__(self, value: str):
        if not isinstance(value, str) or not len(value) == 10 or not value.isdigit():
            raise ValueError(f"[ERROR] Номер {value} невірного формату.")
        super().__init__(value)
        self.value = value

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

    def validation(idx: int, mode: str = "raise", default=None):
        '''
        Validation number

        ● idx - index for argument

        ● mode - checking a value in List:
            raise or return (default=None)
            mode=other - raise ValueError
        '''

        def decorator(func):
            """ Декоратор валідує номер та його наявність у списку (об'єкти Phone хешовані за атрибутом self.value) """
            @wraps(func)
            def wrapper(self, *args, **kwargs):
                num = args[idx]
                phone = Phone(num)

                if phone not in self.phones:
                    if mode == "raise":
                        raise ValueError(f"[ERROR] Номер {num} не існує.")
                    elif mode == "return":
                        return default
                    else:
                        raise ValueError(f"Декоратор не підтримує аргумент {mode}")
                    
                return func(self, *args, **kwargs)
            return wrapper
        return decorator

# -----------------------------------------------------------------------------

    #Додавання телефонів
    def add_phone(self, num: str):
        self.phones.append(Phone(num))

# -----------------------------------------------------------------------------

    @validation(0, mode="raise")        # mode="raise" (для зручності читання)
    #Видалення телефонів
    def delete_phone(self, num: str):
        self.phones.remove(Phone(num))

# -----------------------------------------------------------------------------

    @validation(0, mode="raise")
    #Редагування телефонів
    def edit_phone(self, old_num: str, new_num: str):
        self.phones[self.phones.index(Phone(old_num))] = Phone(new_num)
                                                                                                                                                            
# -----------------------------------------------------------------------------

    @validation(0, mode="return")
    #Пошук телефону
    def find_phone(self, num: str) -> Phone | None:  
        return Phone(num)
             
# -----------------------------------------------------------------------------

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"
    
#⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶⊷⊶

#Клас для зберігання та управління записами
class AddressBook(UserDict):

    def key_guard(idx: int, *, typemode=(1, 1), contains=(1, 1), obj=None, variable=None):
        '''
        Validation keys

        ● idx - index for argument

        ● obj - validation class obj

        ● typemode - type(str or Record) validation
            typemode[0] - activate (value=1)
            typemode[1] - raise (value=1) | return variable=None (value=other)

        ● contains - checking a key in the dict
            contains[0] - activate (value=1)
            contains[1] - raise (value=1) | return variable=None (value=other)
        '''

        def decorator(func):
            """ Декоратор валідує дві основні умови для ключів (тип даних та наявність у словнику) """
            @wraps(func)
            def wrapper(self, *args, **kw):
                key = args[idx]
                t   = ([*typemode] if isinstance(typemode, tuple) else [typemode]) + [0, 0]
                c   = ([*contains] if isinstance(contains, tuple) else [contains]) + [0, 0]
                
                params  = {
                    'typemode': (t[0], t[1]), 
                    'contains': (c[0], c[1])
                }

                # Перевірка типу даних
                if not isinstance(key, str if obj is None else Record) or not key:
                    match params:
                        case {'typemode': (1, 1)}:
                            raise TypeError(f"[ERROR] Ключ {key} невірного типу або формату.")
                        case {'typemode': (1, _)}:
                            return variable
                
                # Перевірка ключа у словнику
                if key not in self:
                    match params:
                        case {'contains': (1, 1)}:
                            raise KeyError(f"[ERROR] Ім'я {key} не існує.")
                        case {'contains': (1, _)}:
                            return variable

                return func(self, *args, **kw)
            return wrapper
        return decorator

# -----------------------------------------------------------------------------
    
    @key_guard(0, typemode=(1, 1), contains=0, obj=True)
    # Додавання записів
    def add_record(self, rec: Record):
        self[rec.name.value] = rec

# -----------------------------------------------------------------------------

    @key_guard(0, typemode=(1, 1), contains=(1, 1))
    #Пошук записів за іменем
    def find(self, key: str) -> Record | None:
        return self[key]

# -----------------------------------------------------------------------------

    @key_guard(0, typemode=(1, 1), contains=(1, 1))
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


john.delete_phone("1112223333")
print(john)

# Видалення запису
book.delete("John")

print(book)
