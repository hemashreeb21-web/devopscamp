def welcome():
    print("Welcome to the DevOps Camp Project!")

def basic_function():
    return "This is a basic function."


def login(username, password):
    if username == "admin" and password == "1234":
        return True
    return False

def add_task(task, task_list):
    task_list.append(task)
    return task_list

def send_notification(user, message):
    print(f"Sending notification to {user}: {message}")
    return True


if __name__ == "__main__":
    welcome()
