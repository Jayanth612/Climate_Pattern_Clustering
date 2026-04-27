# 🌍 Climate Pattern Clustering - Frontend Guide

## Project Overview

This is a complete web-based frontend for the **Agent-Based Climate Pattern Clustering System** - designed to detect extreme weather patterns using advanced machine learning and AI agents.

### Features

✅ **Interactive Data Upload** - Upload CSV files or load example datasets
✅ **Data Preprocessing** - Automatic scaling and normalization
✅ **K-Means Clustering** - Identify climate patterns
✅ **Anomaly Detection** - Detect extreme weather events using DBSCAN
✅ **Interactive Visualization** - PCA-based 2D cluster visualization
✅ **AI Analysis** - Multiple agents analyze results (Reactive, Deliberative, Learning)
✅ **Comprehensive Reports** - Generate detailed analysis reports
✅ **Responsive Design** - Works on desktop, tablet, and mobile devices

## System Architecture

### Frontend Stack
- **HTML5** - Semantic markup
- **CSS3** - Modern, responsive styling
- **JavaScript (ES6+)** - Interactive UI and API communication
- **Plotly.js** - Interactive data visualization

### Backend Stack
- **Flask** - Python web framework
- **Scikit-learn** - Machine learning (K-means, DBSCAN)
- **Pandas** - Data manipulation
- **Plotly** - Advanced visualizations
- **NumPy** - Numerical computing

## Installation & Setup

### Step 1: Install Dependencies

1. Navigate to the project directory:
```bash
cd "c:\Documents\IARE\project\AI Specialist\climate_agent_system"
```

2. Activate Python virtual environment (if using one):
```bash
venv\Scripts\activate
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

### Step 2: Verify Installation

Ensure all packages are installed:
```bash
pip list
```

Required packages should include:
- flask
- flask-cors
- plotly
- scikit-learn
- pandas
- numpy
- joblib

## Running the Application

### Method 1: Using Python Command

```bash
python app.py
```

The application will start on `http://localhost:5000`

### Method 2: Using the Batch Script

A batch script `run_frontend.bat` is provided for easy startup:

```bash
run_frontend.bat
```

### Method 3: Using Flask CLI

```bash
flask run
```

## Usage Guide

### Step 1: Upload Data 📤
1. Click the **"Data Upload"** tab
2. Either:
   - Drag and drop a CSV file into the upload area
   - Click "Choose File" to select a CSV
   - Load an example dataset from the provided options
3. Review the data summary and preview

### Step 2: Preprocess Data 🔄
1. Click the **"✓ Preprocess Data"** button
2. The system will normalize and scale the data
3. Proceed to the next step when complete

### Step 3: Run Clustering Analysis 🔌
1. Click the **"Analysis"** tab
2. Adjust the number of clusters (2-10) using the slider
3. Click **"🔄 Run Clustering Analysis"**
4. View the results:
   - Silhouette Score (higher is better)
   - Davies-Bouldin Index (lower is better)
   - Cluster distribution
   - AI interpretations of each cluster

### Step 4: Visualize Results 📊
1. Click the **"Visualization"** tab
2. Click **"📈 Generate Visualization"**
3. Interact with the plot:
   - Hover over points for details
   - Click legend items to toggle clusters
   - Use zoom and pan tools

**Visualization Guide:**
- Different colors = different climate patterns
- Red X marks = extreme weather anomalies
- PC1 & PC2 = Principal Components (variance explained shown)

### Step 5: Generate Report 📋
1. Click the **"Report"** tab
2. Click **"📄 Generate Report"**
3. Review comprehensive analysis results
4. Download as JSON or print the report

## Understanding the Results

### Silhouette Score
- **Range:** -1 to 1
- **Interpretation:**
  - Close to 1: Well-separated clusters
  - Close to 0: Overlapping clusters
  - Close to -1: Poor clustering

### Davies-Bouldin Index
- **Lower is better**
- Measures cluster separation and compactness
- Range: 0 to infinity

### Cluster Interpretations
Each cluster is analyzed by AI agents to describe what it represents in terms of climate patterns (e.g., "High temperature and humidity conditions").

### Anomalies
Points marked with red X are extreme weather events detected by the DBSCAN algorithm. These don't fit into any major climate pattern.

## API Endpoints

The Flask backend provides the following API endpoints:

```
POST   /api/upload              - Upload CSV file
POST   /api/preprocess          - Preprocess data
POST   /api/cluster             - Run clustering analysis
GET    /api/visualize           - Generate visualization
GET    /api/report              - Generate analysis report
GET    /api/statistics          - Get data statistics
GET    /api/examples            - List example datasets
GET    /api/load-example/<file> - Load example dataset
POST   /api/reset               - Reset all data
```

## Data Format Requirements

### CSV File Requirements
- **Format:** CSV (Comma-Separated Values)
- **Headers:** First row must contain column names
- **Data:** All columns should be numeric
- **Minimum rows:** 10
- **Recommended rows:** 100+

### Example CSV Structure
```csv
temperature,humidity,pressure,wind_speed,precipitation
25.5,65.3,1013.2,12.5,0.0
26.1,68.2,1012.8,10.2,0.1
24.8,62.1,1014.1,15.3,0.0
...
```

## Example Datasets

The system includes example climate datasets in the `/datasets` folder:
- `climate_data.csv` - Sample climate measurements
- `POWER_Regional_Daily_*.csv` - NASA POWER climate data

## Troubleshooting

### Application won't start
1. Check Python version (3.7+)
2. Verify virtual environment is activated
3. Run `pip install -r requirements.txt` again
4. Check if port 5000 is available

### Upload fails
1. Ensure file is in CSV format
2. Check file has headers
3. Verify all columns contain numeric data
4. File should have at least 10 rows

### Clustering fails
1. Ensure data is preprocessed first
2. Check data contains enough unique values
3. Try different number of clusters
4. Ensure dataset has at least 10 samples

### Visualization not showing
1. Clear browser cache (Ctrl+F5)
2. Check browser console for errors (F12)
3. Ensure clustering analysis ran successfully
4. Try generating new visualization

### Performance issues
1. For large datasets (>100K rows), processing may take longer
2. Reduce dataset size for testing
3. Use recent version of web browser

## File Structure

```
climate_agent_system/
├── app.py                      # Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── run_frontend.bat           # Windows startup script
├── run_frontend.sh            # Linux/Mac startup script
├── config.py                  # Configuration
├── clustering_engine.py       # Clustering logic
├── data_loader.py             # Data loading
├── evaluation.py              # Performance metrics
├── preprocessing_agent.py     # Data preprocessing
├── main.py                    # Original CLI application
│
├── agents/                     # AI agents
│   ├── __init__.py
│   ├── reactive_agent.py      # Reactive agent
│   ├── deliberative_agent.py  # Deliberative agent
│   └── learning_agent.py      # Learning agent
│
├── tools/                      # Utility tools
│   ├── __init__.py
│   ├── visualization_tool.py  # Visualization utilities
│   └── report_generator.py    # Report generation
│
├── templates/                  # HTML templates
│   └── index.html             # Main dashboard
│
├── static/                     # Static files
│   ├── css/
│   │   └── style.css          # Main stylesheet
│   └── js/
│       └── app.js             # Frontend logic
│
├── datasets/                   # Example datasets
│   └── climate_data.csv
│
└── models/                     # Saved models (created at runtime)
```

## Technology Stack Summary

| Layer | Technology |
|-------|-----------|
| **Frontend** | HTML5, CSS3, JavaScript |
| **Backend** | Flask, Python |
| **ML/Data** | Scikit-learn, Pandas, NumPy |
| **Visualization** | Plotly, Matplotlib |
| **Database** | In-memory (session-based) |
| **Deployment** | Flask development server |

## Advanced Configuration

### Modify Clustering Parameters

Edit `config.py`:
```python
N_CLUSTERS = 4           # Default number of clusters
DBSCAN_EPS = 1.2        # DBSCAN epsilon parameter
DBSCAN_MIN_SAMPLES = 8  # Minimum samples for DBSCAN
```

### Change Port Number

In `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change 5000 to desired port
```

### Production Deployment

For production deployment, use WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## Security Notes

⚠️ **Current Implementation:**
- Debug mode is enabled by default (development only)
- CORS is enabled (allow all origins)
- File upload directory should be monitored

**For Production:**
1. Set `debug=False`
2. Restrict CORS origins
3. Implement file validation
4. Add authentication
5. Use HTTPS
6. Set up proper file upload limits

## Performance Considerations

- **Preprocessing:** O(n) complexity
- **K-Means:** O(nkt) where k=clusters, t=iterations
- **Visualization:** Generated on-demand
- **Memory:** Depends on dataset size

### Recommended Specifications
- **CPU:** Dual-core minimum
- **RAM:** 4GB minimum, 8GB recommended
- **Storage:** 100MB minimum

## Contact & Support

For issues or questions:
1. Check the Help tab in the application
2. Review the troubleshooting section
3. Check browser console for errors (F12)
4. Verify all dependencies are installed

## License

This project is part of the AI Specialist program at IARE.

## Version History

### v1.0 (Current)
- ✅ Complete web interface
- ✅ K-means clustering
- ✅ DBSCAN anomaly detection
- ✅ Interactive visualization
- ✅ Pretty comprehensive reporting
- ✅ Multiple AI agents integration
- ✅ Responsive design

---

**Last Updated:** March 2026
**Status:** ✅ Production Ready
