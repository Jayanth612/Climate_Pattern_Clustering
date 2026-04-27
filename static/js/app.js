// Climate Pattern Clustering Frontend Application

// State Management
const state = {
    dataLoaded: false,
    preprocessed: false,
    clustered: false,
    currentReport: null
};

// Initialize on document load
document.addEventListener('DOMContentLoaded', function() {
    setupEventListeners();
    loadExamples();
    initializeUI();
});

// Setup all event listeners
function setupEventListeners() {
    // Navigation tabs
    document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            switchTab(this.getAttribute('data-tab'), this);
        });
    });

    // File upload
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('fileInput');

    dropZone.addEventListener('click', () => fileInput.click());
    
    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });
    
    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragover');
    });
    
    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        if (e.dataTransfer.files.length) {
            fileInput.files = e.dataTransfer.files;
            uploadFile();
        }
    });

    fileInput.addEventListener('change', uploadFile);

    // Buttons
    document.getElementById('preprocessBtn').addEventListener('click', preprocessData);
    document.getElementById('clusterBtn').addEventListener('click', runClustering);
    document.getElementById('visualizeBtn').addEventListener('click', generateVisualization);
    document.getElementById('reportBtn').addEventListener('click', generateReport);
    document.getElementById('resetBtn').addEventListener('click', resetSystem);
    document.getElementById('downloadReportBtn').addEventListener('click', downloadReport);
    document.getElementById('printReportBtn').addEventListener('click', printReport);

    // Cluster slider
    const nClustersSlider = document.getElementById('nClusters');
    const nClustersValue = document.getElementById('nClustersValue');
    
    nClustersSlider.addEventListener('input', function() {
        nClustersValue.value = this.value;
    });
    
    nClustersValue.addEventListener('input', function() {
        if (this.value >= 2 && this.value <= 10) {
            nClustersSlider.value = this.value;
        }
    });
}

// Initialize UI
function initializeUI() {
    updateSystemStatus('Ready');
    disableButtons();
}

// Switch between tabs
function switchTab(tabName, activeButton = null) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });

    // Remove active class from all buttons
    document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab
    document.getElementById(tabName).classList.add('active');

    // Add active class to button from click or from tab name for programmatic calls.
    const buttonToActivate = activeButton || document.querySelector(`.nav-btn[data-tab="${tabName}"]`);
    if (buttonToActivate) {
        buttonToActivate.classList.add('active');
    }
}

// Load example datasets
async function loadExamples() {
    try {
        const response = await fetch('/api/examples');
        const data = await response.json();

        if (data.success && data.examples.length > 0) {
            const grid = document.getElementById('examplesGrid');
            grid.innerHTML = '';

            data.examples.forEach(example => {
                const card = document.createElement('div');
                card.className = 'example-card';
                card.innerHTML = `
                    <div class="example-card-name">📊 ${example.name}</div>
                    <button class="example-card-action" onclick="loadExampleDataset('${example.name}')">
                        Load Example
                    </button>
                `;
                grid.appendChild(card);
            });
        } else {
            document.getElementById('examplesGrid').innerHTML = '<p>No examples available</p>';
        }
    } catch (error) {
        console.error('Error loading examples:', error);
    }
}

// Load example dataset
async function loadExampleDataset(filename) {
    try {
        updateSystemStatus('Loading example...');
        const response = await fetch(`/api/load-example/${encodeURIComponent(filename)}`);
        const data = await response.json();

        if (data.success) {
            displayDataInfo(data.data_info);
            state.dataLoaded = true;
            state.preprocessed = false;
            state.clustered = false;
            enableButton('preprocessBtn');
            disableButtons(['clusterBtn', 'visualizeBtn', 'reportBtn']);
            showAlert(`Example "${filename}" loaded successfully!`, 'success');
            updateSystemStatus('Data Loaded');
        } else {
            showAlert(data.error, 'error');
        }
    } catch (error) {
        showAlert('Failed to load example dataset: ' + error.message, 'error');
    }
}

// Upload file
async function uploadFile() {
    try {
        const fileInput = document.getElementById('fileInput');
        const file = fileInput.files[0];

        if (!file) return;

        updateSystemStatus('Uploading...');
        const formData = new FormData();
        formData.append('file', file);

        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            displayDataInfo(data.data_info);
            state.dataLoaded = true;
            state.preprocessed = false;
            state.clustered = false;
            enableButton('preprocessBtn');
            disableButtons(['clusterBtn', 'visualizeBtn', 'reportBtn']);
            showAlert('File uploaded successfully!', 'success');
            updateSystemStatus('Data Loaded');
        } else {
            showAlert(data.error, 'error');
            updateSystemStatus('Upload Failed');
        }
    } catch (error) {
        showAlert('Upload failed: ' + error.message, 'error');
        updateSystemStatus('Upload Failed');
    }
}

// Display data information
function displayDataInfo(info) {
    const infoBox = document.getElementById('dataInfo');
    document.getElementById('dataRows').textContent = info.rows;
    document.getElementById('dataCols').textContent = info.columns;

    // Display columns
    const columnList = document.getElementById('columnList');
    columnList.innerHTML = '';
    info.column_names.forEach(col => {
        const li = document.createElement('li');
        li.textContent = col;
        columnList.appendChild(li);
    });

    // Display preview
    displayDataPreview(info.preview);

    infoBox.classList.remove('hidden');
}

// Display data preview
function displayDataPreview(preview) {
    const previewDiv = document.querySelector('.preview-table');
    if (preview.length === 0) return;

    const columns = Object.keys(preview[0]);
    let html = '<table><thead><tr>';

    columns.forEach(col => {
        html += `<th>${col}</th>`;
    });
    html += '</tr></thead><tbody>';

    preview.forEach(row => {
        html += '<tr>';
        columns.forEach(col => {
            html += `<td>${row[col]}</td>`;
        });
        html += '</tr>';
    });

    html += '</tbody></table>';
    previewDiv.innerHTML = html;
}

// Preprocess data
async function preprocessData() {
    try {
        if (!state.dataLoaded) {
            showAlert('Please upload or load a dataset before preprocessing.', 'warning');
            updateSystemStatus('No Data Loaded');
            return;
        }

        updateSystemStatus('Preprocessing...');
        document.getElementById('preprocessBtn').disabled = true;

        const response = await fetch('/api/preprocess', {
            method: 'POST'
        });

        const data = await response.json();

        if (response.ok) {
            state.preprocessed = true;
            enableButton('clusterBtn');
            showAlert('Data preprocessing completed!', 'success');
            updateSystemStatus('Ready for Clustering');
        } else {
            // Backend cache may have reset after server restart.
            if (response.status === 400 && (data.error || '').toLowerCase().includes('no data uploaded')) {
                state.dataLoaded = false;
                state.preprocessed = false;
                state.clustered = false;
                disableButtons(['preprocessBtn', 'clusterBtn', 'visualizeBtn', 'reportBtn']);
                showAlert('Server session was reset. Please upload or load a dataset again.', 'warning');
                updateSystemStatus('Server Reset - Reload Data');
                return;
            }
            showAlert(data.error, 'error');
        }
    } catch (error) {
        showAlert('Preprocessing failed: ' + error.message, 'error');
    } finally {
        document.getElementById('preprocessBtn').disabled = !state.dataLoaded;
    }
}

// Run clustering
async function runClustering() {
    try {
        if (!state.preprocessed) {
            showAlert('Please preprocess data first', 'warning');
            return;
        }

        updateSystemStatus('Running clustering...');
        showProcessing(true);
        document.getElementById('clusterBtn').disabled = true;

        const nClusters = parseInt(document.getElementById('nClusters').value);

        const response = await fetch('/api/cluster', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ n_clusters: nClusters })
        });

        const data = response.json();
        const result = await data;

        if (response.ok) {
            state.clustered = true;
            displayClusteringResults(result.clustering_info);
            enableButton('visualizeBtn');
            enableButton('reportBtn');
            showAlert('Clustering analysis completed!', 'success');
            updateSystemStatus('Clustering Complete');
            switchTab('analysis');
        } else {
            showAlert(result.error, 'error');
        }
    } catch (error) {
        showAlert('Clustering failed: ' + error.message, 'error');
    } finally {
        showProcessing(false);
        document.getElementById('clusterBtn').disabled = !state.preprocessed;
    }
}

// Display clustering results
function displayClusteringResults(info) {
    const resultsBox = document.getElementById('clusteringResults');

    document.getElementById('totalClusters').textContent = info.n_clusters;
    document.getElementById('silhouetteScore').textContent = info.silhouette_score.toFixed(4);
    document.getElementById('daviesBouldinScore').textContent = info.davies_bouldin_score.toFixed(4);
    document.getElementById('extremeEventsCount').textContent = info.extreme_events_detected;

    // Display cluster distribution chart
    const clusterDist = info.cluster_distribution;
    const clusterLabels = clusterDist.map((_, i) => `Cluster ${i}`);

    const chartData = [{
        x: clusterLabels,
        y: clusterDist,
        type: 'bar',
        marker: { color: '#2196F3' }
    }];

    const layout = {
        title: 'Cluster Distribution',
        xaxis: { title: 'Cluster' },
        yaxis: { title: 'Number of Points' },
        margin: { l: 50, r: 50, t: 50, b: 50 }
    };

    Plotly.newPlot('clusterDistChart', chartData, layout, { responsive: true });

    // Display interpretations
    const interpBox = document.getElementById('interpretationsBox');
    interpBox.innerHTML = '';

    for (const [cluster, meaning] of Object.entries(info.interpretations)) {
        const item = document.createElement('div');
        item.className = 'interpretation-item';
        item.innerHTML = `
            <strong>Cluster ${cluster}:</strong>
            <p>${meaning}</p>
        `;
        interpBox.appendChild(item);
    }

    resultsBox.classList.remove('hidden');
}

// Generate visualization
async function generateVisualization() {
    try {
        if (!state.clustered) {
            showAlert('Please run clustering first', 'warning');
            return;
        }

        updateSystemStatus('Generating visualization...');
        document.getElementById('visualizeBtn').disabled = true;
        document.getElementById('visualizationLoading').classList.remove('hidden');

        const response = await fetch('/api/visualize');
        const data = await response.json();

        if (response.ok) {
            const plotDiv = document.getElementById('clusterPlot');
            Plotly.newPlot('clusterPlot', data.figure.data, data.figure.layout, { responsive: true });
            plotDiv.classList.remove('hidden');
            showAlert('Visualization generated successfully!', 'success');
            updateSystemStatus('Ready');
            switchTab('visualization');
        } else {
            showAlert(data.error, 'error');
        }
    } catch (error) {
        showAlert('Visualization failed: ' + error.message, 'error');
    } finally {
        document.getElementById('visualizeBtn').disabled = !state.clustered;
        document.getElementById('visualizationLoading').classList.add('hidden');
    }
}

// Generate report
async function generateReport() {
    try {
        if (!state.clustered) {
            showAlert('Please run clustering first', 'warning');
            return;
        }

        updateSystemStatus('Generating report...');
        document.getElementById('reportBtn').disabled = true;

        const response = await fetch('/api/report');
        const data = await response.json();

        if (response.ok) {
            state.currentReport = data.report;
            displayReport(data.report);
            showAlert('Report generated successfully!', 'success');
            updateSystemStatus('Ready');
            switchTab('report');
        } else {
            showAlert(data.error, 'error');
        }
    } catch (error) {
        showAlert('Report generation failed: ' + error.message, 'error');
    } finally {
        document.getElementById('reportBtn').disabled = !state.clustered;
    }
}

// Display report
function displayReport(report) {
    const reportContent = document.getElementById('reportContent');
    const reportHTML = document.getElementById('reportHTML');

    let html = '<div class="report">';

    // Header
    html += `<div class="report-section">
        <h3>Climate Pattern Clustering Analysis Report</h3>
        <p><strong>Generated:</strong> ${report.data_summary.date_generated}</p>
    </div>`;

    // Data Summary
    html += `<div class="report-section">
        <h3>Data Summary</h3>
        <div class="report-item">
            <label>Total Records:</label>
            <strong>${report.data_summary.total_records}</strong>
        </div>
        <div class="report-item">
            <label>Total Features:</label>
            <strong>${report.data_summary.total_features}</strong>
        </div>
    </div>`;

    // Clustering Results
    html += `<div class="report-section">
        <h3>Clustering Results</h3>
        <div class="report-item">
            <label>Number of Clusters:</label>
            <strong>${report.clustering_results.total_clusters}</strong>
        </div>
        <div class="report-item">
            <label>Cluster Distribution:</label>
            <strong>${report.clustering_results.cluster_distribution.join(', ')}</strong>
        </div>
        <h4>Cluster Interpretations:</h4>`;

    for (const [cluster, meaning] of Object.entries(report.clustering_results.cluster_interpretations)) {
        html += `<div class="report-item" style="margin-left: 20px;">
            <label>Cluster ${cluster}:</label>
            <strong>${meaning}</strong>
        </div>`;
    }

    html += '</div>';

    // Anomaly Analysis
    html += `<div class="report-section">
        <h3>Anomaly/Extreme Weather Analysis</h3>
        <div class="report-item">
            <label>Total Anomalies Detected:</label>
            <strong>${report.anomaly_analysis.total_anomalies}</strong>
        </div>
        <div class="report-item">
            <label>Anomaly Percentage:</label>
            <strong>${report.anomaly_analysis.anomaly_percentage}</strong>
        </div>
    </div>`;

    html += '</div>';
    reportHTML.innerHTML = html;
    reportContent.classList.remove('hidden');

    // Enable download and print buttons
    enableButton('downloadReportBtn');
    enableButton('printReportBtn');
}

// Download report as JSON
function downloadReport() {
    if (!state.currentReport) return;

    const element = document.createElement('a');
    element.href = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(state.currentReport, null, 2));
    element.download = `climate_report_${new Date().getTime()}.json`;
    element.click();
    showAlert('Report downloaded successfully!', 'success');
}

// Print report
function printReport() {
    const printWindow = window.open('', '', 'height=600,width=800');
    printWindow.document.write(document.getElementById('reportHTML').innerHTML);
    printWindow.document.close();
    printWindow.print();
}

// Reset system
async function resetSystem() {
    try {
        const confirmed = confirm('Are you sure you want to reset the system? All data will be cleared.');
        if (!confirmed) return;

        updateSystemStatus('Resetting...');

        const response = await fetch('/api/reset', { method: 'POST' });
        const data = await response.json();

        if (response.ok) {
            // Clear state
            state.dataLoaded = false;
            state.preprocessed = false;
            state.clustered = false;
            state.currentReport = null;

            // Clear UI
            document.getElementById('dataInfo').classList.add('hidden');
            document.getElementById('clusteringResults').classList.add('hidden');
            document.getElementById('clusterPlot').classList.add('hidden');
            document.getElementById('reportContent').classList.add('hidden');
            document.getElementById('fileInput').value = '';

            // Reset buttons
            disableButtons();

            switchTab('upload');
            showAlert('System reset successfully!', 'success');
            updateSystemStatus('Ready');
        } else {
            showAlert(data.error, 'error');
        }
    } catch (error) {
        showAlert('Reset failed: ' + error.message, 'error');
    }
}

// Utility Functions

function updateSystemStatus(status) {
    const statusEl = document.getElementById('system-status');
    statusEl.textContent = status;
    statusEl.classList.remove('ready', 'processing');
    if (status === 'Ready' || status === 'Data Loaded' || status === 'Ready for Clustering' || status === 'Clustering Complete') {
        statusEl.classList.add('ready');
    } else {
        statusEl.classList.add('processing');
    }
}

function showAlert(message, type = 'info') {
    const alertBox = document.getElementById('alertBox');
    alertBox.textContent = message;
    alertBox.className = `alert-box ${type}`;
    alertBox.classList.remove('hidden');

    setTimeout(() => {
        alertBox.classList.add('hidden');
    }, 4000);
}

function showProcessing(show) {
    const indicator = document.getElementById('processingIndicator');
    if (show) {
        indicator.classList.remove('hidden');
    } else {
        indicator.classList.add('hidden');
    }
}

function enableButton(buttonId) {
    const btn = document.getElementById(buttonId);
    if (btn) btn.disabled = false;
}

function enableButtons(buttonIds) {
    buttonIds.forEach(id => enableButton(id));
}

function disableButton(buttonId) {
    const btn = document.getElementById(buttonId);
    if (btn) btn.disabled = true;
}

function disableButtons(buttonIds = ['preprocessBtn', 'clusterBtn', 'visualizeBtn', 'reportBtn']) {
    buttonIds.forEach(id => disableButton(id));
}
