import json#JSON сохраняет данные в файл 
#  Инициализация данных (ДО главного цикла, чтобы данные не стирались) 
# Создаем список [] и cловарь {} созданый в переменной my_data
my_data = {
    "films": [],
    "phone": {},
}
try:
    with open("save.json", "r", encoding="utf-8") as file:
        my_data = json.load(file)
except FileNotFoundError:
    print("Файл не создан, берем пустые данные")
def save_data(data):#Функция которая сробатывает при вызове. В данном случае это save_data
    with open("save.json","w", encoding = "utf-8") as file:
        json.dump(data,file,ensure_ascii=False,indent= 4)
films = my_data["films"] #список[]
phone = my_data["phone"] #словарь{}
# 2. Главный цикл программы
while True:
    command = input("\nEnter command (help — список команд): ").strip().lower()

    if command == "exit":
        print("Выход")
        break

    elif command == "help":
        print("Exit - выход\nFilms - список фильмов\nPhone - список контактов")
        
    # 3. Раздел работы со списком фильмов
    elif command == "films":
        while True:
            print("\nТекущий список фильмов:")
            #index это переменная в которую складывают цифры
            #enumerate берет каждый фильм из films и номерует с 1 а не с 0
            for index, film in enumerate(sorted(films), start=1):
                print(f"{index}. {film}")
            if not films:
                print("\nСписок фильмов пуст")
                

            films_command = input("\nДобавить фильм - 1\nУдалить фильм - 2\nСписок уникальных фильмов - 3\nВыход в главное меню - 4\nВыберите действие: ").strip()
            if films_command == "1":
                films_add = input("Какой фильм вы хотите добавить? ").strip()
                films.append(films_add)# append добавляет
                print(f"\nФильм '{films_add}' добавлен в список фильмов.")
                save_data(my_data)

            elif films_command == "2":
                films_del = input("\nКакой фильм вы хотите удалить? ").strip()
                if films_del in films:
                    films.remove(films_del)# Remove удаляет
                    print(f"\nФильм '{films_del}' удален из списка фильмов.")
                    save_data(my_data)
                else:
                    print("\nТакого фильма нет в списке.")
                
            elif films_command == "3":
                uniq_sorted = sorted(set(films))
                print(f"\n Всего фильмов: {len(films)}, уникальных: {len(uniq_sorted)}")
                print("Уникальные фильмы по алфавиту:", ", ".join(uniq_sorted))
            elif films_command == '4':
                print("Выход в главное меню")
                break
            else:
                print("НЕВЕРНАЯ КОМАНДА!")
                    

    # 4. Раздел работы со словарем контактов
    elif command == "phone":
        while True:
            phone_command = input(
                "\nНайти по имени - 1\nДобавить контакт - 2\nУдалить контакт - 3\nВывести все контакты- 4\nВыйти в главное меню - 5\nВыберите действие: "
            ).strip()
            if phone_command == '1':
                while True:
                    search_name = input("\nВведите имя для поиска: ").strip()
                    if search_name in phone:
                        print(f"\nНомер контакта {search_name}: {phone[search_name]}")
                    else:
                        print("Контакт с таким именем не найден.")
                    cont = input("\nВы хотите продолжить искать?(Yes/No): ").strip().lower()
                    if cont == "no":
                        print("\nВыход в меню")
                        break
                    elif cont == "yes":
                        continue
                        
            elif phone_command == "2":
                    while True:
                        new_name = input("\nВведите имя нового контакта: ").strip()
                        new_number = input("\nВведите номер телефона: ").strip()
                        if not new_name.replace(" ", "").replace("-", "").isalpha(): #Проверка оператора new_name на отсутствие цифр.  Replace(" ","").replace("-", "") добавляет разрешение использовать пробел и -, а isalpha и есть строковый метод для букв
                            print("\nОшибка! Имя может содержать только буквы, пробелы и дефис.")
                            continue
                        elif (new_name, new_number) in phone.items():
                            print("\nТакой контакт с этим же номером уже есть в списке!")
                        elif new_name in phone:
                            print(f"\nИмя '{new_name}' уже занято (номер: {phone[new_name]}).")
                            print("Введите другое имя (например, добавьте фамилию), чтобы не перезаписать контакт.")
                            continue  # Возвращаем пользователя в начало цикла для повторного ввода
                        elif new_number.removeprefix("+").isdigit():
                            phone[new_name] = new_number
                            print(f"\nКонтакт {new_name} успешно добавлен!")
                            save_data(my_data)
                            break
                        else:
                            print("\nОшибка! Вводить в номер можно только + и цифры.")
                            continue

                
            elif phone_command == '3':
                while True:
                    phone_del = input("\nКакой контакт вы хотите удалить? ").strip()
                    if phone_del in phone:
                        del phone [phone_del]
                        print(f"\nКонтакт '{phone_del}' удален из списка контактов.")
                        save_data(my_data)
                    else:
                        print("\nКонтакт с таким именем не найден")
                    cont3 = input("\nХотите удалить снова?(Yes/No): ").strip().lower()
                    if cont3 == "no":
                        print("\nВыход в меню")
                        break
                    elif cont3 == "yes":
                        continue
                
            elif phone_command == "4":
                #(name,numbers) - в имя записывается от items ключ а в numbers значение тем самым можем вывести и имя и номер
                for i, (name, numbers) in enumerate(sorted(phone.items()), start=1): # Здесь добавлено items() что бы отображало еще и номера (Выдает ключ и значение в переменную name и numbers)
                    print(f"\n{i}.{name} - {numbers}")
                if not phone:
                    print("\nСписок контактов пуст")

            
            elif phone_command == '5':
                print("\nВыход в главное меню")
                break

            else:
                print("\nНеверная команда")
    else:
        print("\nНеверная команда")