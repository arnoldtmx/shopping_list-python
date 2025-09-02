# برنامه مدیریت لیست خرید

shopping_list = []  # لیست خالی برای ذخیره خریدها

while True:
    print("\n--- منوی لیست خرید ---")
    print("1. اضافه کردن کالا")
    print("2. حذف کالا")
    print("3. نمایش لیست خرید")
    print("4. خروج")

    choice = input("یک گزینه انتخاب کن (1-4): ")

    if choice == "1":
        item = input("نام کالا رو وارد کن: ")
        shopping_list.append(item)
        print(f"✅ {item} به لیست اضافه شد.")

    elif choice == "2":
        item = input("نام کالایی که میخوای حذف کنی رو وارد کن: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(f"❌ {item} از لیست حذف شد.")
        else:
            print("⚠️ این کالا توی لیست نیست!")

    elif choice == "3":
        if shopping_list:
            print("\n📋 لیست خرید:")
            for i, item in enumerate(shopping_list, start=1):
                print(f"{i}. {item}")
        else:
            print("🛒 لیست خرید خالیه.")

    elif choice == "4":
        print("👋 برنامه بسته شد.")
        break

    else:
        print("⚠️ گزینه نامعتبر! دوباره تلاش کن.")