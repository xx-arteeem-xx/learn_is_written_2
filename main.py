import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_welcome():
    print("╔══════════════════════════════════════════════╗")
    print("║           ШИФР ЦЕЗАРЯ - ЗАДАЧИ               ║")
    print("║                                              ║")
    print("║  1. Зашифрование слова                       ║")
    print("║  2. Расшифрование криптограммы               ║")
    print("║  3. Атака по известному открытому тексту     ║")
    print("║  4. Полный перебор ключей                    ║")
    print("║                                              ║")
    print("║  Введите 'q' для выхода                      ║")
    print("╚══════════════════════════════════════════════╝")

def create_russian_alphabet():
    alphabet = []
    for i in range(1072, 1104):
        alphabet.append(chr(i))
    alphabet.insert(6, 'ё')
    return alphabet

def caesar_encrypt(word, key):
    alphabet = create_russian_alphabet()
    result = []
    
    print("\n┌──────┬──────────┬────────┬──────────────┐")
    print("│ Буква│ Исходная │ Сдвиг  │ Зашифрованная│")
    print("│      │ позиция  │        │   позиция    │")
    print("├──────┼──────────┼────────┼──────────────┤")
    
    for char in word:
        if char in alphabet:
            orig_pos = alphabet.index(char)
            new_pos = (orig_pos + key) % 33
            result.append(alphabet[new_pos])
            print(f"│  {char}   │     {orig_pos:<2}   │   {key:<2}   │      {new_pos:<2}      │")
        else:
            result.append(char)
    
    print("└──────┴──────────┴────────┴──────────────┘")
    encrypted_word = ''.join(result)
    print(f"\nРезультат: {encrypted_word}")
    return encrypted_word

def caesar_decrypt(cryptogram, key):
    alphabet = create_russian_alphabet()
    result = []
    
    print("\n┌──────┬──────────┬────────┬───────────────┐")
    print("│ Буква│ Исходная │ Сдвиг  │ Расшифрованная│")
    print("│      │ позиция  │        │   позиция     │")
    print("├──────┼──────────┼────────┼───────────────┤")
    
    for char in cryptogram:
        if char in alphabet:
            orig_pos = alphabet.index(char)
            new_pos = (orig_pos - key) % 33
            result.append(alphabet[new_pos])
            print(f"│  {char}   │     {orig_pos:<2}   │   {key:<2}   │       {new_pos:<2}      │")
        else:
            result.append(char)
    
    print("└──────┴──────────┴────────┴───────────────┘")
    decrypted_word = ''.join(result)
    print(f"\nРезультат: {decrypted_word}")
    return decrypted_word

def known_plaintext_attack(plaintext, cryptogram):
    alphabet = create_russian_alphabet()
    
    if len(plaintext) != len(cryptogram):
        print("Ошибка: Длина слова и криптограммы должна совпадать")
        return None
    
    print("\n┌──────────┬─────────────┬─────────┬─────────┬──────┐")
    print("│ Открытая │ Шифрованная │ Позиция │ Позиция │ Ключ │")
    print("│  буква   │    буква    │ открытой│ шифр.   │      │")
    print("├──────────┼─────────────┼─────────┼─────────┼──────┤")
    
    keys = []
    for i in range(len(plaintext)):
        plain_char = plaintext[i]
        crypt_char = cryptogram[i]
        
        if plain_char in alphabet and crypt_char in alphabet:
            plain_pos = alphabet.index(plain_char)
            crypt_pos = alphabet.index(crypt_char)
            key = (crypt_pos - plain_pos) % 33
            keys.append(key)
            print(f"│     {plain_char}    │       {crypt_char}     │    {plain_pos:<2}   │    {crypt_pos:<2}   │  {key:<2}  │")

    print("└──────────┴─────────────┴─────────┴─────────┴──────┘")
    
    if len(set(keys)) == 1:
        print(f"\nНайденный ключ: {keys[0]}")
        return keys[0]
    else:
        print(f"\nОбнаружены различные ключи: {keys}")
        return keys

def brute_force_attack(cryptogram):
    alphabet = create_russian_alphabet()
    
    print("\n┌────────┬──────────────┬─────────────────┐")
    print("│  Ключ  │  Расшифровка │   Проверка      │")
    print("├────────┼──────────────┼─────────────────┤")
    
    results = []
    for key in range(33):
        decrypted = []
        for char in cryptogram:
            if char in alphabet:
                pos = alphabet.index(char)
                new_pos = (pos - key) % 33
                decrypted.append(alphabet[new_pos])
            else:
                decrypted.append(char)
        
        decrypted_word = ''.join(decrypted)
        results.append((key, decrypted_word))
        
        check = "✓" if is_valid_russian_word(decrypted_word) else "✗"
        print(f"│   {key:<2}   │ {decrypted_word:<12} │       {check}         │")
    
    print("└────────┴──────────────┴─────────────────┘")
    
    valid_results = [(k, w) for k, w in results if is_valid_russian_word(w)]
    if valid_results:
        print(f"\nНаиболее вероятные варианты:")
        for key, word in valid_results:
            print(f"Ключ {key}: {word}")
    else:
        print(f"\nАвтоматически не найдено подходящих слов.")
        print("Проверьте результаты вручную.")
    
    return results

def is_valid_russian_word(word):
    common_words = ['привет', 'мир', 'слово', 'текст', 'шифр', 'ключ', 
                   'задача', 'решение', 'алфавит', 'буква', 'число']
    return word in common_words

def get_input(prompt, type_func=str):
    while True:
        try:
            value = input(prompt).strip().lower()
            if type_func == str:
                return value
            return type_func(value)
        except ValueError:
            print("Ошибка! Введите корректное значение.")

def main():
    while True:
        clear_screen()
        print_welcome()
        
        choice = input("\nВыберите задачу (1-4): ").strip()
        
        if choice == 'q':
            break
            
        if choice == '1':
            print("\n=== ЗАДАЧА 1: Зашифрование слова ===")
            word = get_input("Слово = ").lower()
            key = get_input("Ключ = ", int)
            caesar_encrypt(word, key)
            
        elif choice == '2':
            print("\n=== ЗАДАЧА 2: Расшифрование криптограммы ===")
            cryptogram = get_input("Криптограмма = ").lower()
            key = get_input("Ключ = ", int)
            caesar_decrypt(cryptogram, key)
            
        elif choice == '3':
            print("\n=== ЗАДАЧА 3: Атака по известному открытому тексту ===")
            plaintext = get_input("Слово = ").lower()
            cryptogram = get_input("Криптограмма = ").lower()
            known_plaintext_attack(plaintext, cryptogram)
            
        elif choice == '4':
            print("\n=== ЗАДАЧА 4: Полный перебор ключей ===")
            cryptogram = get_input("Криптограмма = ").lower()
            brute_force_attack(cryptogram)
            
        else:
            print("Неверный выбор!")
            
        input("\nНажмите Enter для продолжения...")

if __name__ == "__main__":
    main()