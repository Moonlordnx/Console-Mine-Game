import os
import subprocess
import time
import threading  # импорт модуля для работы с потоками
""" НЕ Глобальная переменная — это вещи в твоей комнате (только ты ими пользуешься)
Глобальная переменная — это холодильник на кухне (все могут им пользоваться)"""

# Глобальные переменные для хранения состояния игры
balance = 5000  # Начальный баланс
farms = []  # Список ферм
mining_active = True  # Флаг для остановки потока майнинга

# Конфигурация ферм
FARM_TYPES = {
    "1": {"name": "Antminer S19 Pro", "price": 5000, "profit": 100, "desc": "Доход: 100$/сек"},
    "2": {"name": "ASIC", "price": 8000, "profit": 200, "desc": "Доход: 200$/сек"},
    "3": {"name": "hashrate", "price": 12000, "profit": 300, "desc": "Доход: 300$/сек"}
}

def clear():
    subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)  # очистка экрана

def mining_thread():
    """Фоновый поток для майнинга"""
    global balance, mining_active
    while mining_active:
        time.sleep(1)  # Обновляем каждую секунду
        total_profit = sum(farm["profit"] for farm in farms)
        if total_profit > 0:
            balance += total_profit

def show_main_menu():
    clear()
    print("╔════════════════════════════════════════╗")
    print("║       📱 МОЙ ПРОФИЛЬ МАЙНЕРА 📱        ║")
    print("╚════════════════════════════════════════╝")
    print("\n" + "="*50)
    print("🏭 ⚡ МАЙНИНГ ФЕРМА ⚡ 🏭".center(50))
    print("="*50)
    print(f"💰 Баланс: {balance:.2f} $")
    print(f"📱 Ферм: {len(farms)} шт.")
    print("1.🔄 Обновить баланс")
    print("2.⛏️  Мои фермы")
    print("3.🏪 Купить ферму")
    print("4.❌ Выход")

def show_balance_detail():
    """Детальный просмотр и обновление баланса"""
    global balance
    
    while True:  # Добавляем цикл для возможности многократного обновления
        clear()
        print("\n" + "="*50)
        print("💰 ОБНОВЛЕНИЕ БАЛАНСА".center(50))
        print("="*50)
        print(f"Текущий баланс: {balance:.2f} $")
        
        # Показываем статистику майнинга
        if farms:
            total_profit = sum(farm["profit"] for farm in farms)
            print(f"\n📊 Статистика майнинга:")
            print(f"   Ферм в работе: {len(farms)}")
            print(f"   Доход в секунду: {total_profit:.2f} $")
            print(f"   Доход в минуту: {total_profit*60:.2f} $")
            print(f"   Доход в час: {total_profit*3600:.2f} $")
        else:
            print("\n⛔ У вас пока нет ферм!")
            print("   Купите ферму в магазине, чтобы начать зарабатывать!")
        
        print("\n" + "-"*50)
        print("1. 🔄 Обновить баланс (проверить доход)")
        print("2. 💰 Добавить тестовые деньги")
        print("3. 🔙 Вернуться в главное меню")
        print("="*50)
        
        choice = input("Выберите действие: ").strip()
        
        if choice == "1":
            # Принудительное обновление баланса от майнинга
            if farms:
                total_profit = sum(farm["profit"] for farm in farms)
                balance += total_profit
                print(f"\n✅ Баланс обновлен! +{total_profit} $")
                print(f"💰 Новый баланс: {balance:.2f} $")
            else:
                print("\n⛔ Нет ферм для майнинга!")
            time.sleep(2)
            
        elif choice == "2":
            # Тестовое добавление денег
            try:
                amount = float(input("Введите сумму для добавления: "))
                balance += amount
                print(f"\n✅ Добавлено {amount} $")
                print(f"💰 Новый баланс: {balance:.2f} $")
                time.sleep(2)
            except ValueError:
                print("\n❌ Ошибка! Введите число")
                time.sleep(1.5)
                
        elif choice == "3":
            break
            
        else:
            print("\n❌ Неверный выбор!")
            time.sleep(1.5)

def show_my_farms():
    """Показать мои фермы"""
    clear()
    print("\n" + "="*50)
    print("⛏️  МОИ ФЕРМЫ".center(50))
    print("="*50)
    
    if not farms:
        print("\n📭 У вас пока нет ферм!")
        print("Купите ферму в магазине!")
    else:
        print(f"\nВсего ферм: {len(farms)}")
        print("-"*50)
        total_profit = 0
        for i, farm in enumerate(farms, 1):
            print(f"{i}. {farm['name']}")
            print(f"   💰 Доход: {farm['profit']} $/сек")
            print(f"   💵 Цена покупки: {farm['price']} $")
            total_profit += farm['profit']
            print()
        print("-"*50)
        print(f"💰 Общий доход: {total_profit} $/сек")
    
    print("\n" + "="*50)
    input("Нажмите Enter для возврата в меню...")

def show_shop():
    """Магазин ферм"""
    global balance, farms
    
    while True:
        clear()
        print("\n" + "="*50)
        print("🏪 МАГАЗИН ФЕРМ".center(50))
        print("="*50)
        print(f"💰 Ваш баланс: {balance:.2f} $\n")
        
        for key, farm in FARM_TYPES.items():
            print(f"{key}. {farm['name']}")
            print(f"   💵 Цена: {farm['price']} $")
            print(f"   📈 {farm['desc']}")
            print()
        
        print("4. 🔙 Назад в главное меню")
        print("="*50)
        
        choice = input("Выберите ферму для покупки (1-3) или 4 для выхода: ").strip()
        
        if choice == "4":
            break
        
        if choice in FARM_TYPES:
            farm = FARM_TYPES[choice]
            
            if balance >= farm["price"]:
                balance -= farm["price"]
                farms.append({
                    "name": farm["name"],
                    "profit": farm["profit"],
                    "price": farm["price"]
                })
                
                print(f"\n✅ Поздравляем! Вы купили {farm['name']}!")
                print(f"💰 Остаток на балансе: {balance:.2f} $")
                print(f"⛏️  Теперь вы зарабатываете +{farm['profit']} $/сек")
                time.sleep(3)
            else:
                print(f"\n❌ Недостаточно средств!")
                print(f"   Нужно: {farm['price']} $")
                print(f"   У вас: {balance:.2f} $")
                print(f"   Не хватает: {farm['price'] - balance:.2f} $")
                time.sleep(3)
        else:
            print("\n❌ Неверный выбор!")
            time.sleep(1.5)

def main():
    global mining_active
    
    # Запускаем поток майнинга
    mining_thread_instance = threading.Thread(target=mining_thread, daemon=True)
    mining_thread_instance.start()
    
    try:
        while True:
            show_main_menu()
            
            choice = input("Выберите действия 1-4: ").strip()
            
            if choice == "1":
                show_balance_detail()
            
            elif choice == "2":
                show_my_farms()
                    
            elif choice == "3":
                show_shop()
                
            elif choice == "4":
                clear()
                print("⏏️  Выход из майнинг фермы...")
                mining_active = False  # Останавливаем поток майнинга
                time.sleep(1.2)
                clear()
                break
                
            else:
                clear()
                print("❌ Неверный выбор")
                time.sleep(1.4)
    except KeyboardInterrupt:
        print("\n\n⏏️  Программа прервана пользователем")
        mining_active = False

# Запуск игры
if __name__ == "__main__":
    main()
