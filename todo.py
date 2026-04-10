todo_list = []

def add_todo():
    task = input("할 일을 입력하세요: ")
    todo_list.append(task)
    print("✅ 추가되었습니다.")

def show_todos():
    if not todo_list:
        print("할 일이 없습니다.")
        return
    for i, task in enumerate(todo_list, start=1):
        print(f"{i}. {task}")

def delete_todo():
    show_todos()
    try:
        num = int(input("삭제할 번호: "))
        todo_list.pop(num - 1)
        print("🗑 삭제되었습니다.")
    except (ValueError, IndexError):
        print("⚠ 잘못된 입력입니다.")

while True:
    print("\n1. 추가 2. 보기 3. 삭제 4. 종료")
    choice = input("선택: ")

    if choice == "1":
        add_todo()
    elif choice == "2":
        show_todos()
    elif choice == "3":
        delete_todo()
    elif choice == "4":
        print("프로그램 종료")
        break
