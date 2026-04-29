# 测试脚本，用于验证 Todo API 的逻辑
from main import app, todos, Todo, TodoCreate, TodoUpdate

# 测试获取所有 Todo
print("测试获取所有 Todo:")
print(todos)

# 测试创建 Todo
print("\n测试创建 Todo:")
todo_create = TodoCreate(title="测试任务", completed=False)
new_todo = Todo(id=1, **todo_create.dict())
todos.append(new_todo)
print(todos)

# 测试获取单个 Todo
print("\n测试获取单个 Todo:")
for todo in todos:
    if todo.id == 1:
        print(todo)

# 测试更新 Todo
print("\n测试更新 Todo:")
todo_update = TodoUpdate(title="更新后的任务", completed=True)
for todo in todos:
    if todo.id == 1:
        update_data = todo_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(todo, key, value)
        print(todo)

# 测试删除 Todo
print("\n测试删除 Todo:")
todo_id_to_delete = 1
for index, todo in enumerate(todos):
    if todo.id == todo_id_to_delete:
        todos.pop(index)
        print("Todo 删除成功")
        break
print(todos)
