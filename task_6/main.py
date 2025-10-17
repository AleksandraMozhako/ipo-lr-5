# Можако Александра
with open('//fs-s-kz/Profiles/students/GR_87/Можако Александра/ИПО/ipo-lr-5/text.txt', 'r', encoding='UTF-8') as input_file: # Открываем файл 'text.txt' в режиме чтения ('r')
    with open('//fs-s-kz/Profiles/students/GR_87/Можако Александра/ИПО/ipo-lr-5/output.txt', 'w', encoding='UTF-8') as output_file:  # Открываем файл 'output.txt' в режиме записи ('w')
     for line in input_file: # Проходим по каждой строке в файле input_file
        reversed_line = line.strip()[::-1] + '\n' # 1. Убираем пробелы и символы переноса строки с помощью strip() и переворачиваем строку
        output_file.write(reversed_line) # Записываем перевёрнутую строку в файл output_file



           