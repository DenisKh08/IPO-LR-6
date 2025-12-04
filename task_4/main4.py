#Денис
#создаём функцию, которая будет обрабатывать файл
#(находить строки с заданным поиском строки...
#...сортировать строки по длине и считать их колличество)
def process_file_and_search(process_file_and_search):
    try:
#Запрашивает у пользователя строку для поиска.
        search_query = input("Введите строку для поиска: ")
#сохдаём пустой список
        found_lines = []
#открываем текстовый файл
        with open('text.txt', 'r', encoding='utf-8') as file:
            for line in file:
#Удаляем пробельные символы в начале и конце строки, включая \n
                clean_line = line.strip() 
                if search_query in clean_line:
                    found_lines.append(clean_line)

#Находит и выводит все строки, которые содержат искомую подстроку, 
# а также их количество.
        count = len(found_lines)
        print(f"Найдено строк, содержащих '{search_query}': {count}")
#условие, если переменная > 0
        if count > 0:
#Сортирует найденные строки в порядке их длины (от самой короткой к самой длинной) и выводит их.
#Используем sorted() с ключом len для сортировки по длине.
            found_lines_sorted = sorted(found_lines, key=len)
#выводим написанный текст           
            print("Найденные строки, отсортированные по длине (от короткой к длинной):")
#цикл, в котором выводим все отсортированные линии из всех линий
            for sorted_line in found_lines_sorted:
                print(sorted_line)
#если таковых строк нету, то выводим текст
        else:
            print("Совпадений не найдено.")

    except FileNotFoundError:
        print(f"Ошибка: Файл 'text.txt' не найден.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

# Пример использования с именем файла 'text.txt', как в задании
if __name__ == "__main__":
    process_file_and_search('text.txt')