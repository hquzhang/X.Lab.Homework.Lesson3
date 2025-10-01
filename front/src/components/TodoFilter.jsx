function TodoFilter({ filter, onFilterChange, completedCount, totalCount }) {
  return (
    <div className="todo-filter">
      <div className="filter-buttons">
        <button
          className={`filter-btn ${filter === 'all' ? 'active' : ''}`}
          onClick={() => onFilterChange('all')}
        >
          全部 ({totalCount})
        </button>
        <button
          className={`filter-btn ${filter === 'active' ? 'active' : ''}`}
          onClick={() => onFilterChange('active')}
        >
          未完成 ({totalCount - completedCount})
        </button>
        <button
          className={`filter-btn ${filter === 'completed' ? 'active' : ''}`}
          onClick={() => onFilterChange('completed')}
        >
          已完成 ({completedCount})
        </button>
      </div>
    </div>
  );
}

export default TodoFilter;

