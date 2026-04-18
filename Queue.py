# Queue Implementation using List

queue = []

while True:
    print("\n=== QUEUE MENU ===")
    print("1. Enqueue (Add item)")
    print("2. Dequeue (Remove item)")
    print("3. Display Queue")
    print("4. Peek (Front item)")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item to add: ")
        queue.append(item)
        print("Item added to queue.")

    elif choice == "2":
        if len(queue) == 0:
            print("Queue is empty. Cannot dequeue.")
        else:
            removed = queue.pop(0)
            print("Removed item:", removed)

    elif choice == "3":
        if len(queue) == 0:
            print("Queue is empty.")
        else:
            print("Queue:", queue)

    elif choice == "4":
        if len(queue) == 0:
            print("Queue is empty.")
        else:
            print("Front item:", queue[0])

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")