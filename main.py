from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# 创建 FastAPI 应用实例，我使用 FastAPI 实例化了 app
app = FastAPI()

# 定义 Todo 数据模型，我利用 Pydantic 的 BaseModel 定义了三个数据模型：
class Todo(BaseModel):
    id: int
    title: str
    completed: bool = False

# 定义创建 Todo 时的请求模型（不需要 id，由系统自动生成）
class TodoCreate(BaseModel):
    title: str
    completed: bool = False

# 定义更新 Todo 时的请求模型（所有字段都是可选的）
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    completed: Optional[bool] = None

# 全局列表，用于存储 Todo 数据（模拟数据库）
todos = []

# 自动生成 Todo ID 的函数
def generate_todo_id() -> int:
    if not todos:
        return 1
    return max(todo.id for todo in todos) + 1

# 根路径，返回欢迎信息
@app.get("/")
def read_root():
    return {"message": "欢迎使用 Todo List API"}

# 获取所有 Todo 列表
@app.get("/todos", response_model=List[Todo])
def get_todos():
    """
    获取所有待办事项列表
    """
    return todos

# 根据 ID 获取单个 Todo
@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    """
    根据 ID 获取单个待办事项
    """
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo 不存在")

# 创建新的 Todo
@app.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    """
    创建新的待办事项
    """
    # 生成新的 ID
    new_id = generate_todo_id()
    # 创建新的 Todo 对象
    new_todo = Todo(id=new_id, **todo.dict())
    # 添加到列表
    todos.append(new_todo)
    return new_todo

# 更新 Todo
@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_update: TodoUpdate):
    """
    更新待办事项
    """
    for todo in todos:
        if todo.id == todo_id:
            # 更新字段（只更新提供的字段）
            update_data = todo_update.dict(exclude_unset=True)
            for key, value in update_data.items():
                setattr(todo, key, value)
            return todo
    raise HTTPException(status_code=404, detail="Todo 不存在")

# 删除 Todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    """
    删除待办事项
    """
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"message": "Todo 删除成功"}
    raise HTTPException(status_code=404, detail="Todo 不存在")
