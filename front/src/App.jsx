import { useState, useEffect } from 'react';
import TodoForm from './components/TodoForm';
import TodoList from './components/TodoList';
import TodoFilter from './components/TodoFilter';
import todoAPI from './services/api';
import './App.css';

function App() {
  const [todos, setTodos] = useState([]);
  const [filter, setFilter] = useState('all');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // 加载待办事项
  const loadTodos = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await todoAPI.getTodos(filter);
      setTodos(data);
    } catch (err) {
      setError('加载待办事项失败: ' + err.message);
      console.error('Error loading todos:', err);
    } finally {
      setLoading(false);
    }
  };

  // 初始加载和过滤器变化时重新加载
  useEffect(() => {
    loadTodos();
  }, [filter]);

  // 添加待办事项
  const handleAddTodo = async (title) => {
    try {
      const newTodo = await todoAPI.createTodo(title);
      // 重新加载以保持过滤器一致性
      await loadTodos();
    } catch (err) {
      alert('添加失败: ' + err.message);
      console.error('Error adding todo:', err);
    }
  };

  // 切换完成状态
  const handleToggleTodo = async (id) => {
    try {
      await todoAPI.toggleTodo(id);
      // 重新加载以保持过滤器一致性
      await loadTodos();
    } catch (err) {
      alert('更新失败: ' + err.message);
      console.error('Error toggling todo:', err);
    }
  };

  // 删除待办事项
  const handleDeleteTodo = async (id) => {
    if (!window.confirm('确定要删除这个待办事项吗？')) {
      return;
    }

    try {
      await todoAPI.deleteTodo(id);
      await loadTodos();
    } catch (err) {
      alert('删除失败: ' + err.message);
      console.error('Error deleting todo:', err);
    }
  };

  // 清除已完成
  const handleClearCompleted = async () => {
    if (!window.confirm('确定要清除所有已完成的待办事项吗？')) {
      return;
    }

    try {
      await todoAPI.clearCompleted();
      await loadTodos();
    } catch (err) {
      alert('清除失败: ' + err.message);
      console.error('Error clearing completed:', err);
    }
  };

  // 清除全部
  const handleClearAll = async () => {
    if (!window.confirm('确定要清除所有待办事项吗？此操作不可恢复！')) {
      return;
    }

    try {
      await todoAPI.clearAll();
      await loadTodos();
    } catch (err) {
      alert('清除失败: ' + err.message);
      console.error('Error clearing all:', err);
    }
  };

  // 计算统计信息
  const completedCount = todos.filter(todo => todo.completed).length;
  const totalCount = todos.length;

  return (
    <div className="app">
      <div className="container">
        <h1 className="app-title">待办事项</h1>
        
        {error && <div className="error-message">{error}</div>}
        
        <TodoForm onAddTodo={handleAddTodo} />
        
        <TodoFilter
          filter={filter}
          onFilterChange={setFilter}
          completedCount={completedCount}
          totalCount={totalCount}
        />
        
        {loading ? (
          <div className="loading">加载中...</div>
        ) : (
          <>
            <TodoList
              todos={todos}
              onToggle={handleToggleTodo}
              onDelete={handleDeleteTodo}
            />
            
            <div className="action-buttons">
              <button
                className="clear-btn"
                onClick={handleClearCompleted}
                disabled={completedCount === 0}
              >
                清除已完成
              </button>
              <button
                className="clear-all-btn"
                onClick={handleClearAll}
                disabled={totalCount === 0}
              >
                清除全部
              </button>
            </div>
          </>
        )}
      </div>
    </div>
  );
}

export default App;

