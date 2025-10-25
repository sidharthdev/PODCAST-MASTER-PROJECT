# 🐍 Conda Setup Guide for Podcast Mastering

## 📥 **Download Miniconda**

1. **Go to**: https://docs.conda.io/en/latest/miniconda.html
2. **Download**: `Miniconda3-latest-Windows-x86_64.exe`
3. **File size**: ~50MB (much smaller than Anaconda's 3GB)

## 🔧 **Installation Steps**

### **Step 1: Run the Installer**
- Double-click the downloaded `.exe` file
- Follow the installation wizard

### **Step 2: Important Settings**
- ✅ **"Add conda to PATH"** - **CRITICAL!** Check this box
- ✅ **"Register conda as default Python"** - Optional but helpful
- ✅ **"Install for all users"** - If you want system-wide access

### **Step 3: Restart Terminal**
- Close your current terminal/PowerShell
- Open a new terminal/PowerShell window
- This ensures PATH changes take effect

## ✅ **Verify Installation**

After restarting your terminal, run:
```bash
conda --version
```

You should see something like: `conda 23.x.x`

## 🚀 **Create the Podcast Mastering Environment**

Once conda is installed, run these commands in your project directory:

```bash
# Navigate to your project (if not already there)
cd "C:\Users\sidhu\PODCAST MASTER PROJECT"

# Create the environment
conda env create -f environment.yml

# Activate the environment
conda activate podcast-mastering

# Verify installation
python -c "import librosa, soundfile, torch, fastapi; print('✅ All dependencies installed!')"
```

## 🎵 **Start the Application**

```bash
# Start the API server
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# In another terminal, start the frontend
cd frontend
npm install
npm run dev
```

## 🔧 **Troubleshooting**

### **If conda command not found:**
1. Restart your terminal
2. Check if conda is in PATH: `echo $env:PATH`
3. Try: `C:\Users\sidhu\miniconda3\Scripts\conda.exe --version`

### **If environment creation fails:**
1. Update conda: `conda update conda`
2. Try: `conda env create -f environment.yml --force`

### **If packages fail to install:**
1. Try: `conda install -c conda-forge librosa soundfile`
2. Check: `conda list` to see what's installed

## 📚 **Why Miniconda vs Anaconda?**

| Feature | Miniconda | Anaconda |
|---------|-----------|----------|
| **Size** | ~50MB | ~3GB |
| **Speed** | Fast | Slower |
| **Packages** | Minimal | Many pre-installed |
| **Control** | Full control | Some bloat |
| **Best for** | This project | Data science beginners |

## 🎯 **Next Steps After Installation**

1. **Install Miniconda** (follow steps above)
2. **Restart terminal**
3. **Run the setup commands**
4. **Start developing!**

---

**Need help?** The conda installation usually takes 5-10 minutes and solves all the dependency issues we encountered with pip!



