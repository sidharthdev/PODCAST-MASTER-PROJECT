# Podcast Mastering API

A comprehensive podcast mastering application built with FastAPI, featuring advanced audio processing, genre-specific mastering presets, and machine learning-powered genre classification.

## ✨ Features

- **Advanced Audio Processing**
  - Noise reduction using noisereduce and librosa
  - Dynamic range compression and limiting
  - EQ adjustments and loudness normalization
  - Spectral gating and adaptive noise reduction

- **Genre-Specific Mastering**
  - True Crime: Dramatic storytelling with atmospheric sound
  - Comedy: Energetic and punchy sound for comedic timing
  - Business: Professional and clear dialogue
  - General: Balanced for all content types

- **Machine Learning**
  - Genre classification using audio features
  - MFCC, spectral, and rhythm feature extraction
  - Random Forest classifier for genre prediction

- **REST API**
  - FastAPI backend with comprehensive endpoints
  - User authentication and file management
  - Background processing for large files
  - Real-time processing status

- **Modern Frontend**
  - Next.js React application
  - TypeScript support
  - Tailwind CSS styling
  - Responsive design

- **Production Ready**
  - Docker containerization
  - CI/CD pipelines
  - Environment-specific configuration
  - Comprehensive testing

## 🏗️ Project Structure

```
podcast-mastering/
│
├── .cursor/                  # Cursor-specific config (auto-generated)
├── .github/                  # CI/CD workflows
│   └── workflows/
│       ├── ci.yml            # Continuous Integration
│       ├── cd.yml            # Continuous Deployment
│       └── model-training.yml # ML model training
│
├── audio_processing/        # Core audio logic (Librosa, PyTorch, etc.)
│   ├── __init__.py
│   ├── noise_reduction.py    # Noisereduce/Librosa scripts
│   ├── genre_presets/        # Genre-specific EQ/compression
│   │   ├── true_crime.py
│   │   ├── comedy.py
│   │   ├── business.py
│   │   └── __init__.py
│   ├── mastering.py          # CloudBounce/Librosa mastering
│   └── utils.py              # Helper functions (file I/O, etc.)
│
├── backend/                  # FastAPI app
│   ├── __init__.py
│   ├── main.py               # FastAPI app entry point
│   ├── routes/               # API endpoints
│   │   ├── audio.py          # /master, /upload, etc.
│   │   ├── auth.py           # User auth (Supabase)
│   │   └── __init__.py
│   ├── models/               # Database models (SQLAlchemy)
│   │   ├── user.py
│   │   └── __init__.py
│   ├── schemas/              # Pydantic models
│   │   ├── audio.py
│   │   └── __init__.py
│   ├── services/             # Business logic
│   │   ├── audio_service.py  # Calls audio_processing/
│   │   └── __init__.py
│   ├── config.py             # App config (API keys, etc.)
│   └── Dockerfile            # Containerization
│
├── config/                   # Environment-specific configuration
│   ├── loader.py             # Configuration loader
│   ├── development.yaml      # Dev environment config
│   ├── staging.yaml          # Staging environment config
│   └── production.yaml       # Production environment config
│
├── data/                     # Data assets (git-ignored)
│   ├── training/             # Training data for ML models
│   │   ├── audio/           # Raw audio files
│   │   ├── features/        # Extracted features
│   │   └── labels/          # Training labels
│   ├── samples/             # Sample audio files
│   ├── models/              # Trained models
│   └── exports/             # Generated reports
│
├── assets/                   # Static assets
│   ├── images/              # Images and graphics
│   ├── audio/               # Audio assets
│   ├── documents/           # Documentation assets
│   └── templates/           # File templates
│
├── ml_models/                # PyTorch/Scikit-learn models
│   ├── genre_classifier/     # Trained model + scripts
│   │   ├── train.py
│   │   ├── model.pkl         # Saved model
│   │   └── __init__.py
│   └── __init__.py
│
├── tests/                    # Unit/integration tests
│   ├── test_audio.py
│   └── test_api.py
│
├── scripts/                  # One-off scripts (data prep, etc.)
│   ├── train_model.py        # Train genre classifier
│   └── process_batch.py      # Batch process audio files
│
├── frontend/                 # Next.js frontend
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Next.js pages
│   │   ├── styles/          # CSS styles
│   │   ├── utils/           # Utility functions
│   │   └── types/           # TypeScript types
│   ├── public/              # Static assets
│   ├── package.json         # Node.js dependencies
│   ├── tsconfig.json        # TypeScript config
│   └── next.config.js       # Next.js config
│
├── .gitignore                # Ignore env files, etc.
├── requirements.txt          # Python dependencies
├── docker-compose.yml        # Full stack deployment
├── nginx.conf                # Reverse proxy config
├── README.md                 # Project docs
└── env.example               # Environment variables template
```

## 🚀 Quick Start

### Prerequisites

- **Conda** (Miniconda or Anaconda) - Recommended for audio processing
- Node.js 18+
- Docker (optional)

### Installation

#### Option 1: Conda Environment (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd podcast-mastering
   ```

2. **Set up conda environment**
   ```bash
   # Linux/macOS
   chmod +x setup-conda.sh
   ./setup-conda.sh
   
   # Windows
   setup-conda.bat
   ```

3. **Activate environment**
   ```bash
   conda activate podcast-mastering
   ```

4. **Set up Node.js environment**
   ```bash
   cd frontend
   npm install
   cd ..
   ```

#### Option 2: Virtual Environment (Alternative)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd podcast-mastering
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Install system dependencies**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install libsndfile1 libsndfile1-dev ffmpeg
   
   # macOS
   brew install libsndfile ffmpeg
   
   # Windows
   # Download and install FFmpeg, libsndfile manually
   ```

4. **Set up Node.js environment**
   ```bash
   cd frontend
   npm install
   cd ..
   ```

#### Configure Environment

```bash
cp env.example .env
# Edit .env with your API keys and configuration
```

### Running the Application

#### Development Mode

```bash
# Start the API server
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# Start the frontend (in another terminal)
cd frontend
npm run dev
```

#### Production Mode with Docker

```bash
# Start the full stack
docker-compose up -d

# Check status
docker-compose ps
```

## 📚 Usage

### API Endpoints

#### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/auth/me` - Get current user info

#### Audio Processing
- `POST /api/v1/audio/upload` - Upload audio file
- `POST /api/v1/audio/process` - Process audio with mastering
- `GET /api/v1/audio/status/{job_id}` - Get processing status
- `GET /api/v1/audio/download/{file_id}` - Download processed audio
- `POST /api/v1/audio/analyze` - Analyze audio characteristics
- `GET /api/v1/audio/genres` - Get available genres

### Batch Processing

#### Process a directory
```bash
python scripts/process_batch.py /path/to/audio/files --genre true_crime --output-dir processed
```

#### Process from file list
```bash
python scripts/process_batch.py /path/to/audio/files --file-list files.txt --genre comedy
```

### Training Genre Classifier

#### Set up training data
```bash
python scripts/train_model.py --setup-data
```

#### Train the model
```bash
python scripts/train_model.py --data-dir data/training/audio --model-path data/models/genre_classifier/model.pkl
```

## 🔧 Configuration

### Environment Variables

- `DATABASE_URL`: PostgreSQL database URL
- `REDIS_URL`: Redis URL for caching
- `SUPABASE_URL`: Supabase project URL
- `SUPABASE_KEY`: Supabase API key
- `CLOUDBOUNCE_API_KEY`: CloudBounce API key
- `AWS_ACCESS_KEY_ID`: AWS access key
- `AWS_SECRET_ACCESS_KEY`: AWS secret key
- `SECRET_KEY`: JWT secret key

### Environment-Specific Configuration

The application supports multiple environments with centralized configuration:

- **Development**: `config/development.yaml`
- **Staging**: `config/staging.yaml`
- **Production**: `config/production.yaml`

### Audio Processing Settings

- `MAX_FILE_SIZE`: Maximum file size (default: 100MB)
- `ALLOWED_AUDIO_FORMATS`: Supported audio formats
- `UPLOAD_DIR`: Upload directory
- `PROCESSED_DIR`: Processed files directory

## 🧪 Testing

```bash
# Run all tests
pytest

# Run specific test modules
pytest tests/test_audio.py
pytest tests/test_api.py

# Run with coverage
pytest --cov=audio_processing --cov=backend

# Run frontend tests
cd frontend
npm test
```

## 🚀 Deployment

### Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# Scale services
docker-compose up -d --scale api=3
```

### Cloud Deployment

The application is ready for deployment on:
- AWS (ECS, EKS, Lambda)
- Google Cloud (GKE, Cloud Run)
- Azure (Container Instances, AKS)
- Heroku
- DigitalOcean

### CI/CD

The project includes GitHub Actions workflows for:
- Continuous Integration (testing, linting, security scanning)
- Continuous Deployment (staging, production)
- Model Training (automated ML model updates)

## 📊 Monitoring

### Health Checks

- API Health: `GET /health`
- Database Health: Built-in connection monitoring
- Redis Health: Connection monitoring

### Metrics

- Processing metrics
- Performance metrics
- Error rates
- Resource usage

## 🔒 Security

- JWT-based authentication
- CORS configuration
- Input validation
- File upload security
- Environment variable protection

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For questions and support, please open an issue on GitHub or contact the development team.

## 🗺️ Roadmap

- [ ] Real-time audio processing
- [ ] Advanced ML models for audio enhancement
- [ ] Cloud deployment with Kubernetes
- [ ] Mobile app for podcast creators
- [ ] Integration with popular podcast platforms
- [ ] Advanced analytics and insights
- [ ] Multi-language support
- [ ] API rate limiting and quotas