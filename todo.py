import json
import os

FILE = "todos.json"

def load():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return []

def save(todos):
    with open(FILE, "w") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

def show(todos):
    if not todos:
        print("할 일이 없어요!")
        return
    for i, item in enumerate(todos, 1):
        done = "✓" if item["done"] else " "
        print(f"  [{done}] {i}. {item['text']}")

def main():
    todos = load()
    print("\n=== 할 일 관리 앱 ===")
    while True:
        print("\n1) 목록 보기  2) 추가  3) 완료 체크  4) 삭제  5) 종료")
        cmd = input("선택: ").strip()

        if cmd == "1":
            show(todos)
        elif cmd == "2":
            text = input("할 일 입력: ").strip()
            if text:
                todos.append({"text": text, "done": False})
                save(todos)
                print(f"추가됨: {text}")
        elif cmd == "3":
            show(todos)
            num = input("완료할 번호: ").strip()
            if num.isdigit() and 1 <= int(num) <= len(todos):
                todos[int(num)-1]["done"] = True
                save(todos)
                print("완료!")
        elif cmd == "4":
            show(todos)
            num = input("삭제할 번호: ").strip()
            if num.isdigit() and 1 <= int(num) <= len(todos):
                removed = todos.pop(int(num)-1)
                save(todos)
                print(f"삭제됨: {removed['text']}")
        elif cmd == "5":
            print("종료!")
            break

if __name__ == "__main__":
    main()
