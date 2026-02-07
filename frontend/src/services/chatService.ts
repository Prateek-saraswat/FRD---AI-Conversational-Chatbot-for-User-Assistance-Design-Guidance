import axios, { AxiosInstance } from 'axios';
import { ChatRequest, ChatResponse, Message } from '../types';

class ChatService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: import.meta.env.VITE_API_URL || '/api/v1',
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    this.client.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('auth_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    this.client.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          localStorage.removeItem('auth_token');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  async sendMessage(request: ChatRequest): Promise<ChatResponse> {
    const response = await this.client.post<ChatResponse>('/chat/message', request);
    return response.data;
  }

  async sendVoiceMessage(formData: FormData): Promise<ChatResponse> {
    const response = await this.client.post<ChatResponse>('/chat/voice', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  }

  async getHistory(sessionId: string): Promise<Message[]> {
    const response = await this.client.get(`/chat/history/${sessionId}`);
    return response.data.messages;
  }

  async getSessions(): Promise<{ sessions: { id: string; title: string; createdAt: string }[] }> {
    const response = await this.client.get('/chat/sessions');
    return response.data;
  }

  async deleteSession(sessionId: string): Promise<void> {
    await this.client.delete(`/chat/sessions/${sessionId}`);
  }
}

export const chatService = new ChatService();
export default chatService;
