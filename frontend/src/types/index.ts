export interface User {
  user_id: string;
  email: string;
  full_name: string;
  created_at: string;
}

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
  message?: string;
  created_at: string;
  updated_at: string;
  completed_at?: string;
  error_message?: string;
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
  analysis_timestamp: string;
}

export interface Genre {
  name: string;
  description: string;
}

export interface ProcessingOptions {
  noise_reduction: boolean;
  eq_adjustment: boolean;
  compression: boolean;
  loudness_normalization: boolean;
  custom_params?: Record<string, any>;
}

export type ProcessingStatus = 'idle' | 'uploading' | 'processing' | 'completed' | 'error';

export interface ProcessingState {
  status: ProcessingStatus;
  progress: number;
  message?: string;
  error?: string;
  jobId?: string;
  fileId?: string;
}



