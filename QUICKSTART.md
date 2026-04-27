# 🚀 Quick Start Guide

## Climate Pattern Clustering Frontend

Get up and running in 3 minutes!

## Prerequisites

- Python 3.7+
- Windows, Mac, or Linux

## Installation (3 steps)

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Takes approximately 2-3 minutes depending on your internet speed.

### 2️⃣ Run the Application

**Windows:**
```bash
run_frontend.bat
```

**Linux/Mac:**
```bash
bash run_frontend.sh
```

**Or use Python directly:**
```bash
python app.py
```

### 3️⃣ Open in Browser

Navigate to: **http://localhost:5000**

---

## Your First Analysis (5 minutes)

### Step 1: Load Example Data
1. Click **"Data Upload"** tab
2. Click **"Load Example"** button
3. Select any dataset (e.g., `climate_data.csv`)
4. Click **"✓ Preprocess Data"** button

### Step 2: Run Clustering
1. Go to **"Analysis"** tab
2. Click **"🔄 Run Clustering Analysis"** button
3. Wait for analysis to complete (~10 seconds)
4. Check results in green box

### Step 3: Visualize Results
1. Go to **"Visualization"** tab
2. Click **"📈 Generate Visualization"** button
3. Explore the interactive plot
4. Hover over points for details

### Step 4: Get Report
1. Go to **"Report"** tab
2. Click **"📄 Generate Report"** button
3. Download or print as needed

---

## Key Features at a Glance

| Feature | Location | Time |
|---------|----------|------|
| Upload CSV | Data Upload tab | 1 min |
| Load Examples | Data Upload tab | 30 sec |
| Preprocessing | Data Upload tab | 1 min |
| Clustering | Analysis tab | 2 min |
| Visualization | Visualization tab | 1 min |
| Reports | Report tab | 1 min |

---

## Keyboard Shortcuts

- **Ctrl + F5** - Hard refresh (clear cache)
- **F12** - Open developer console (for debugging)
- **Ctrl + P** - Print report

---

## Common Issues & Solutions

### ❌ "Module not found" error
```bash
pip install -r requirements.txt
```

### ❌ Port 5000 already in use
Kill the process or change port in `app.py`:
```python
app.run(host='0.0.0.0', port=8000)  # Change to 8000
```

### ❌ Upload fails
- Use CSV format (not Excel)
- Ensure first row has headers
- All columns should be numeric

### ❌ Clustering gets stuck
- Your dataset might be too large
- Try with example dataset first
- Restart the application

---

## Sample Workflow

```
1. Start Application
   └─→ http://localhost:5000 opens

2. Upload Data
   ├─→ Drag & drop CSV OR
   └─→ Load example dataset

3. Preprocess
   └─→ Click "Preprocess Data"

4. Configure Clustering
   ├─→ Set number of clusters (2-10)
   └─→ Click "Run Clustering"

5. Visualize
   ├─→ View cluster plot
   ├─→ Identify anomalies (red X)
   └─→ Check cluster distribution

6. Report
   ├─→ View detailed analysis
   ├─→ Download as JSON
   └─→ Print for documentation
```

---

## Expected Results

After running clustering, you should see:

✅ Silhouette Score (0.0-1.0) - higher is better
✅ Davies-Bouldin Index - lower is better  
✅ Cluster counts for each group
✅ Extreme weather alerts if anomalies found
✅ Interactive visualization with colors
✅ AI-generated cluster interpretations

---

## Tips & Tricks

### 🎯 Getting Better Results
1. Use datasets with 100+ rows
2. Start with 4 clusters for testing
3. Adjust clusters based on silhouette score
4. Re-run with different parameters

### 📊 Interpreting Visualizations
- **Different Colors** = Different clusters
- **Red X Marks** = Anomalies/Extreme weather
- **Close Clusters** = Similar patterns
- **Spread Points** = Outliers

### ⚡ Performance Tips
- Start with small datasets (< 10,000 rows)
- Use Chrome or Edge for faster visualization
- Clear browser cache if lag occurs
- Close other programs to free memory

---

## Need Help?

1. Check the **"Help"** tab in the app
2. Read **FRONTEND_README.md** for detailed guide
3. Review example datasets
4. Check browser console (F12) for errors

---

## What's Next?

After exploring the basic features:

1. **Try Custom Data** - Upload your own climate data
2. **Experiment with Clusters** - Test 3, 5, 6, etc.
3. **Analyze Anomalies** - Look for extreme weather patterns
4. **Generate Reports** - Export results for analysis
5. **Fine-tune Parameters** - Optimize for better results

---

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **OS** | Windows/Mac/Linux | Windows 10+ / Mac 10.14+ |
| **Python** | 3.7+ | 3.9+ |
| **RAM** | 2GB | 4GB+ |
| **Disk** | 500MB | 1GB |
| **Browser** | Chrome 60+ | Chrome/Edge Latest |

---

## Keyboard Shortcuts in Visualization

- **Scroll** - Zoom in/out
- **Drag** - Pan around
- **Right-click** - Reset view
- **Double-click** - Focus on point

---

## Troubleshooting Quick Reference

```
Issue                    Solution
─────────────────────────────────────────────────────
App won't start          → pip install -r requirements.txt
Port already in use      → Change port in app.py
Upload fails             → Use CSV format, numeric columns
Clustering stuck         → Try smaller dataset first
Visualization blank      → Hard refresh (Ctrl+F5)
Slow performance         → Close other programs
```

---

**Ready to start?**

**Windows:** Double-click `run_frontend.bat`
**Linux/Mac:** Run `bash run_frontend.sh`
**Any system:** Run `python app.py`

🎉 **That's it! Happy clustering!**
