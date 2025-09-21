todos = []

while True:
    print("\n=== TO-DO APP ===")
    print("1. Add To-Do")
    print("2. View To-Dos")
    print("3. Delete a To-Do")
    print("4. Delete All")
    print("5. Quit")

    choice = input("Choose (1-5): ")

    if choice == "1":
        title = input("Title: ")
        date = input("Date: ")
        todos.append((title, date))
        print("✅ Added!")

    elif choice == "2":
        if not todos:
            print("📋 No todos yet.")
        else:
            print("\n📋 To-Do List:")
            for i, (t, d) in enumerate(todos, 1):
                print(f"{i}. {t} — {d}")

    elif choice == "3":
        if not todos:
            print("No todos to delete.")
        else:
            for i, (t, d) in enumerate(todos, 1):
                print(f"{i}. {t} — {d}")
            try:
                i = int(input("Enter number to delete: "))
                if 1 <= i <= len(todos):
                    removed = todos.pop(i-1)
                    print(f"🗑 Deleted: {removed[0]}")
                else:
                    print("❌ Invalid number.")
            except ValueError:
                print("❌ Enter a valid number.")

    elif choice == "4":
        confirm = input("Delete ALL todos? (yes/no): ")
        if confirm.lower() == "yes":
            todos.clear()
            print("🗑 All todos deleted!")
        else:
            print("Canceled.")

    elif choice == "5":
        print("👋 Goodbye!")
        break

    else:
        print("❌ Invalid choice, try again.")


