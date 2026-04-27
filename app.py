#!/usr/bin/env python3
"""
Flask Web Application for Climate Pattern Clustering System
Frontend for Agent-Based Climate Pattern Clustering
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
import json
import os
from datetime import datetime
import traceback
from io import StringIO

from data_loader import load_data
from preprocessing_agent import PreprocessingAgent
from clustering_engine import ClusteringEngine
from evaluation import evaluate_clustering
from agents.reactive_agent import ReactiveAgent
from agents.deliberative_agent import DeliberativeAgent
from tools.visualization_tool import visualize_clusters
from tools.report_generator import generate_report
from sklearn.decomposition import PCA
import plotly.graph_objs as go
import plotly.utils

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

# Global variables for caching
cache = {
    'data': None,
    'X': None,
    'labels': None,
    'anomaly_labels': None,
    'preprocessing_agent': None,
    'clustering_engine': None,
    'interpretations': None,
    'pca': None,
    'feature_columns': None
}

@app.route('/')
def index():
    """Render the main dashboard"""
    return render_template('index.html')


@app.route('/favicon.ico')
def favicon():
    """Avoid browser favicon 404 noise when no icon file is provided."""
    return ('', 204)

@app.route('/api/upload', methods=['POST'])
def upload_data():
    """Handle file upload"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.lower().endswith('.csv'):
            return jsonify({'error': 'Please upload a CSV file'}), 400

        # Load CSV directly from uploaded stream
        raw_text = file.stream.read().decode('utf-8', errors='replace')
        cache['data'] = pd.read_csv(StringIO(raw_text))
        
        # Basic validation
        if cache['data'].shape[0] < 10:
            return jsonify({'error': 'Dataset too small (minimum 10 rows)'}), 400
        
        info = {
            'rows': cache['data'].shape[0],
            'columns': cache['data'].shape[1],
            'column_names': cache['data'].columns.tolist(),
            'dtypes': {col: str(dtype) for col, dtype in cache['data'].dtypes.items()},
            'preview': cache['data'].head(5).to_dict('records')
        }
        
        return jsonify({'success': True, 'data_info': info}), 200
        
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

@app.route('/api/preprocess', methods=['POST'])
def preprocess():
    """Handle data preprocessing"""
    try:
        if cache['data'] is None:
            return jsonify({'error': 'No data uploaded'}), 400

        working_data = cache['data'].copy()
        original_columns = working_data.columns.tolist()

        # Convert all columns to numeric where possible; non-convertible values become NaN
        for column in working_data.columns:
            working_data[column] = pd.to_numeric(working_data[column], errors='coerce')

        # Remove columns that are fully non-numeric
        working_data = working_data.dropna(axis=1, how='all')
        retained_columns = working_data.columns.tolist()
        dropped_columns = [column for column in original_columns if column not in retained_columns]

        if working_data.shape[1] == 0:
            return jsonify({'error': 'No numeric columns found for preprocessing. Please upload a dataset with numeric climate features.'}), 400

        # Fill missing numeric values with column median
        total_missing_before = int(working_data.isna().sum().sum())
        working_data = working_data.fillna(working_data.median(numeric_only=True))

        # Create preprocessing agent
        cache['preprocessing_agent'] = PreprocessingAgent()
        cache['X'] = cache['preprocessing_agent'].fit_transform(working_data)
        cache['feature_columns'] = retained_columns
        
        info = {
            'original_shape': cache['data'].shape,
            'processed_shape': cache['X'].shape,
            'scaling_applied': True,
            'missing_values_handled': total_missing_before > 0,
            'missing_values_filled': total_missing_before,
            'dropped_non_numeric_columns': dropped_columns,
            'used_feature_columns': retained_columns
        }
        
        return jsonify({'success': True, 'preprocessing_info': info}), 200
        
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'Preprocessing failed: {str(e)}'}), 500

@app.route('/api/cluster', methods=['POST'])
def cluster():
    """Run clustering analysis"""
    try:
        if cache['X'] is None:
            return jsonify({'error': 'Data not preprocessed'}), 400

        payload = request.get_json(silent=True) or {}
        n_clusters = payload.get('n_clusters', 4)
        try:
            n_clusters = int(n_clusters)
        except (TypeError, ValueError):
            n_clusters = 4

        if n_clusters < 2:
            n_clusters = 2
        if n_clusters > 10:
            n_clusters = 10
        
        # Clustering engine
        cache['clustering_engine'] = ClusteringEngine()
        # Override n_clusters if needed
        if n_clusters != 4:
            from config import DBSCAN_EPS, DBSCAN_MIN_SAMPLES
            from sklearn.cluster import KMeans, DBSCAN
            cache['clustering_engine'].kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        
        cache['labels'] = cache['clustering_engine'].train_kmeans(cache['X'])
        
        # Anomaly detection: DBSCAN on full data can be very slow for large datasets.
        max_dbscan_rows = 12000
        if len(cache['X']) > max_dbscan_rows:
            rng = np.random.default_rng(42)
            sampled_indices = rng.choice(len(cache['X']), size=max_dbscan_rows, replace=False)
            sampled_labels = cache['clustering_engine'].detect_anomalies(cache['X'][sampled_indices])
            cache['anomaly_labels'] = np.zeros(len(cache['X']), dtype=int)
            cache['anomaly_labels'][sampled_indices] = sampled_labels
        else:
            cache['anomaly_labels'] = cache['clustering_engine'].detect_anomalies(cache['X'])
        
        # Analysis
        reactive = ReactiveAgent()
        extreme_indices = reactive.detect_extreme_events(cache['anomaly_labels'])
        
        deliberative = DeliberativeAgent()
        cache['interpretations'] = deliberative.analyze_clusters(cache['data'].copy(), cache['labels'])
        
        # Evaluation
        eval_result = evaluate_clustering(cache['X'], cache['labels'])
        
        info = {
            'n_clusters': n_clusters,
            'cluster_distribution': np.bincount(cache['labels']).tolist(),
            'silhouette_score': float(eval_result.get('silhouette_score', 0)),
            'davies_bouldin_score': float(eval_result.get('davies_bouldin_score', 0)),
            'extreme_events_detected': len(extreme_indices),
            'interpretations': {str(k): v for k, v in cache['interpretations'].items()}
        }
        
        return jsonify({'success': True, 'clustering_info': info}), 200
        
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'Clustering failed: {str(e)}'}), 500

@app.route('/api/visualize', methods=['GET'])
def visualize():
    """Generate interactive visualization"""
    try:
        if cache['X'] is None or cache['labels'] is None:
            return jsonify({'error': 'No clustering data available'}), 400
        
        # PCA for visualization
        pca = PCA(n_components=2)
        reduced = pca.fit_transform(cache['X'])
        cache['pca'] = pca
        
        # Create Plotly figure
        fig = go.Figure()
        
        # Add cluster points
        for cluster in np.unique(cache['labels']):
            mask = cache['labels'] == cluster
            fig.add_trace(go.Scatter(
                x=reduced[mask, 0],
                y=reduced[mask, 1],
                mode='markers',
                name=f'Cluster {cluster}',
                marker=dict(size=8, opacity=0.7)
            ))
        
        # Add anomalies
        anomaly_mask = cache['anomaly_labels'] == -1
        if np.any(anomaly_mask):
            fig.add_trace(go.Scatter(
                x=reduced[anomaly_mask, 0],
                y=reduced[anomaly_mask, 1],
                mode='markers',
                name='Anomalies',
                marker=dict(
                    size=10,
                    symbol='x',
                    color='red',
                    line=dict(width=2)
                )
            ))
        
        fig.update_layout(
            title='Climate Pattern Clusters (PCA Visualization)',
            xaxis_title=f'PC1 ({pca.explained_variance_ratio_[0]:.2%} variance)',
            yaxis_title=f'PC2 ({pca.explained_variance_ratio_[1]:.2%} variance)',
            hovermode='closest',
            height=600,
            template='plotly_white'
        )
        
        return jsonify({
            'success': True,
            'figure': json.loads(plotly.utils.PlotlyJSONEncoder().encode(fig))
        }), 200
        
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'Visualization failed: {str(e)}'}), 500

@app.route('/api/report', methods=['GET'])
def get_report():
    """Generate analysis report"""
    try:
        if cache['interpretations'] is None:
            return jsonify({'error': 'No clustering analysis available'}), 400
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'data_summary': {
                'total_records': cache['data'].shape[0],
                'total_features': cache['data'].shape[1],
                'date_generated': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            },
            'clustering_results': {
                'total_clusters': len(np.unique(cache['labels'])),
                'cluster_distribution': np.bincount(cache['labels']).tolist(),
                'cluster_interpretations': {str(k): v for k, v in cache['interpretations'].items()}
            },
            'anomaly_analysis': {
                'total_anomalies': len(np.where(cache['anomaly_labels'] == -1)[0]),
                'anomaly_percentage': f"{len(np.where(cache['anomaly_labels'] == -1)[0]) / cache['data'].shape[0] * 100:.2f}%"
            }
        }
        
        return jsonify({'success': True, 'report': report}), 200
        
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'Report generation failed: {str(e)}'}), 500

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get data statistics"""
    try:
        if cache['data'] is None:
            return jsonify({'error': 'No data available'}), 400
        
        stats = {
            'numeric_columns': cache['data'].select_dtypes(['number']).describe().to_dict(),
            'data_shape': cache['data'].shape,
            'missing_values': cache['data'].isnull().sum().to_dict()
        }
        
        return jsonify({'success': True, 'statistics': stats}), 200
        
    except Exception as e:
        return jsonify({'error': f'Statistics generation failed: {str(e)}'}), 500

@app.route('/api/examples', methods=['GET'])
def get_examples():
    """Get example datasets"""
    examples = []
    datasets_dir = 'datasets'
    
    if os.path.exists(datasets_dir):
        for file in os.listdir(datasets_dir):
            if file.endswith('.csv'):
                examples.append({'name': file, 'path': os.path.join(datasets_dir, file)})
    
    return jsonify({'success': True, 'examples': examples}), 200

@app.route('/api/load-example/<filename>', methods=['GET'])
def load_example(filename):
    """Load an example dataset"""
    try:
        safe_filename = os.path.basename(filename)
        filepath = os.path.join('datasets', safe_filename)
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404

        read_errors = []
        dataframe = None

        # Try robust CSV parsing strategies for messy real-world datasets
        for encoding in ['utf-8', 'latin1']:
            try:
                dataframe = pd.read_csv(
                    filepath,
                    encoding=encoding,
                    low_memory=False,
                    on_bad_lines='skip'
                )
                break
            except Exception as read_error:
                read_errors.append(f"{encoding}: {str(read_error)}")

        if dataframe is None:
            return jsonify({'error': f"Failed to parse CSV. Details: {' | '.join(read_errors)}"}), 400

        cache['data'] = dataframe

        preview_df = cache['data'].head(5).replace({np.nan: None})
        
        info = {
            'rows': cache['data'].shape[0],
            'columns': cache['data'].shape[1],
            'column_names': cache['data'].columns.tolist(),
            'dtypes': {col: str(dtype) for col, dtype in cache['data'].dtypes.items()},
            'preview': preview_df.to_dict('records')
        }
        
        return jsonify({'success': True, 'data_info': info}), 200
        
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'Failed to load example: {str(e)}'}), 500

@app.route('/api/reset', methods=['POST'])
def reset():
    """Reset all cached data"""
    global cache
    cache = {
        'data': None,
        'X': None,
        'labels': None,
        'anomaly_labels': None,
        'preprocessing_agent': None,
        'clustering_engine': None,
        'interpretations': None,
        'pca': None,
        'feature_columns': None
    }
    return jsonify({'success': True, 'message': 'System reset'}), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('uploads', exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5000)
