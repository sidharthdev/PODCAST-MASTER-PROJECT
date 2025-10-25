import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for auth
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export interface AudioFile {
  file_id: string;
  filename: string;
  size: number;
  status: string;
}

export interface ProcessingRequest {
  file_id: string;
  file_format: string;
  genre: string;
  noise_reduction: boolean;
  custom_params?: Record<string, any>;
}

export interface ProcessingResponse {
  job_id: string;
  file_id: string;
  status: string;
  message: string;
}

export interface JobStatus {
  job_id: string;
  status: string;
  progress: number;
}

export interface AudioAnalysis {
  file_id: string;
  duration: number;
  sample_rate: number;
  channels: number;
  rms: number;
  peak: number;
  peak_db: number;
  rms_db: number;
  spectral_centroid: number;
  zero_crossing_rate: number;
  mfcc_features: number[];
  silence_segments: Array<{ start: number; end: number }>;
}

export interface Genre {
  name: string;
  description: string;
}

// Auth API
export const authApi = {
  register: async (email: string, password: string, fullName?: string) => {
    const response = await api.post('/api/v1/auth/register', {
      email,
      password,
      full_name: fullName,
    });
    return response.data;
  },

  login: async (email: string, password: string) => {
    const response = await api.post('/api/v1/auth/login', {
      email,
      password,
    });
    return response.data;
  },

  getCurrentUser: async () => {
    const response = await api.get('/api/v1/auth/me');
    return response.data;
  },

  refreshToken: async () => {
    const response = await api.post('/api/v1/auth/refresh');
    return response.data;
  },
};

// Audio API
export const audioApi = {
  upload: async (file: File): Promise<AudioFile> => {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await api.post('/api/v1/audio/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  process: async (request: ProcessingRequest): Promise<ProcessingResponse> => {
    const response = await api.post('/api/v1/audio/process', request);
    return response.data;
  },

  getStatus: async (jobId: string): Promise<JobStatus> => {
    const response = await api.get(`/api/v1/audio/status/${jobId}`);
    return response.data;
  },

  download: async (fileId: string): Promise<Blob> => {
    const response = await api.get(`/api/v1/audio/download/${fileId}`, {
      responseType: 'blob',
    });
    return response.data;
  },

  analyze: async (fileId: string): Promise<AudioAnalysis> => {
    const response = await api.post('/api/v1/audio/analyze', { file_id: fileId });
    return response.data;
  },

  getGenres: async (): Promise<{ genres: string[]; descriptions: Record<string, string> }> => {
    const response = await api.get('/api/v1/audio/genres');
    return response.data;
  },
};

// Health check
export const healthApi = {
  check: async () => {
    const response = await api.get('/health');
    return response.data;
  },
};

export default api;



