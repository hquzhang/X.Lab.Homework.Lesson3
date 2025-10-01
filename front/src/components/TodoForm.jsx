import { useState } from 'react';

function TodoForm({ onAddTodo }) {
  const [title, setTitle] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    
    // 验证输入
    const trimmedTitle = title.trim();
    if (!trimmedTitle) {
      alert('请输入待办事项内容');
      return;
    }

    if (trimmedTitle.length > 255) {
      alert('待办事项内容不能超过255个字符');
      return;
    }

    // 调用添加函数
    onAddTodo(trimmedTitle);
    
    // 清空输入框
    setTitle('');
  };

  return (
    <form className="todo-form" onSubmit={handleSubmit}>
      <input
        type="text"
        className="todo-input"
        placeholder="输入新的待办事项..."
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        maxLength={255}
      />
      <button type="submit" className="add-btn">
        添加
      </button>
    </form>
  );
}

export default TodoForm;

