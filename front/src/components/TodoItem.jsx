function TodoItem({ todo, onToggle, onDelete }) {
  return (
    <li className={`todo-item ${todo.completed ? 'completed' : ''}`}>
      <span className="todo-text">{todo.title}</span>
      <div className="todo-actions">
        <button
          className="complete-btn"
          onClick={() => onToggle(todo.id)}
        >
          {todo.completed ? '取消完成' : '完成'}
        </button>
        <button
          className="delete-btn"
          onClick={() => onDelete(todo.id)}
        >
          删除
        </button>
      </div>
    </li>
  );
}

export default TodoItem;

