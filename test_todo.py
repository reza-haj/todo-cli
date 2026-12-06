from todo import ToDoList

def test_add_task():
    todo = ToDoList()
    result = todo.add_task("buy milk", "2 liters", "high")
    assert result == True


def test_duplicate_task():
    todo = ToDoList()
    todo.add_task("پایتون", "توضیحات اولیه", "زیاد")

    result = todo.add_task("پایتون", "توضیحات جدید", "کم")

    assert result == False
    assert todo.tasks["پایتون"].description == "توضیحات اولیه"
    
def test_removed_task():
    todo = ToDoList()
    todo.add_task("پایتون", "توضیحات اولیه", "زیاد")
    result = todo.remove_task('پایتون')
    assert result == True

def test_remove_missing_task():
    todo = ToDoList()
    result = todo.remove_task('ناموجود')
    assert result == False

def test_complete_task():
    todo = ToDoList()
    todo.add_task("پایتون", "توضیحات اولیه", "زیاد")
    todo.complete_task("پایتون")
    assert todo.tasks['پایتون'].done == True

def test_save_and_read(tmp_path):
    file_path = tmp_path / 'file.csv'
    todo = ToDoList()
    todo.add_task("پایتون", "توضیحات اولیه", "زیاد")
    todo.complete_task("پایتون")
    todo.write_file(file_path)
    new_todo = ToDoList()
    new_todo.open_file(file_path)
    task = new_todo.tasks['پایتون']
    assert task.done == True
    assert task.description == "توضیحات اولیه"
    assert task.priority == "زیاد"
