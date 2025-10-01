import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api/v1';

// 创建 axios 实例
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// API 服务对象
const todoAPI = {
  // 获取所有待办事项
  getTodos: async (status = 'all') => {
    const response = await apiClient.get('/todos', {
      params: { status },
    });
    return response.data.data;
  },

  // 创建待办事项
  createTodo: async (title) => {
    const response = await apiClient.post('/todos', { title });
    return response.data.data;
  },

  // 获取单个待办事项
  getTodoById: async (id) => {
    const response = await apiClient.get(`/todos/${id}`);
    return response.data.data;
  },

  // 更新待办事项
  updateTodo: async (id, data) => {
    const response = await apiClient.put(`/todos/${id}`, data);
    return response.data.data;
  },

  // 切换完成状态
  toggleTodo: async (id) => {
    const response = await apiClient.patch(`/todos/${id}/toggle`);
    return response.data.data;
  },

  // 删除单个待办事项
  deleteTodo: async (id) => {
    const response = await apiClient.delete(`/todos/${id}`);
    return response.data;
  },

  // 清除已完成的待办事项
  clearCompleted: async () => {
    const response = await apiClient.delete('/todos/completed');
    return response.data;
  },

  // 清除全部待办事项
  clearAll: async () => {
    const response = await apiClient.delete('/todos/all');
    return response.data;
  },
};

export default todoAPI;

