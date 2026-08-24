from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import json
import io
import traceback
from analytics_engine import AdvancedAnalyticsEngine

app = Flask(__name__)
CORS(app)

# Initialize the analytics engine
analytics_engine = AdvancedAnalyticsEngine()

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Advanced Analytics API is running'})

@app.route('/api/analyze-dataset', methods=['POST'])
def analyze_dataset():
    try:
        # Get the uploaded file
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Read the CSV file
        df = pd.read_csv(io.StringIO(file.read().decode('utf-8')))
        
        # Perform deep analysis
        analysis_results = analytics_engine.deep_analyze_dataset(df)
        
        # Generate advanced data story slides
        slides = analytics_engine.generate_advanced_story_slides(df, file.filename)
        
        return jsonify({
            'status': 'success',
            'analysis': analysis_results,
            'data_story_slides': slides,
            'filename': file.filename
        })
    
    except Exception as e:
        print(f"Error in analyze_dataset: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/api/analyze-json', methods=['POST'])
def analyze_json_data():
    try:
        data = request.get_json()
        
        if not data or 'data' not in data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Convert JSON data to DataFrame
        df = pd.DataFrame(data['data'])
        filename = data.get('filename', 'dataset.csv')
        
        # Perform deep analysis
        analysis_results = analytics_engine.deep_analyze_dataset(df)
        
        # Generate advanced data story slides
        slides = analytics_engine.generate_advanced_story_slides(df, filename)
        
        return jsonify({
            'status': 'success',
            'analysis': analysis_results,
            'data_story_slides': slides,
            'filename': filename
        })
    
    except Exception as e:
        print(f"Error in analyze_json_data: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/api/generate-story', methods=['POST'])
def generate_story():
    try:
        data = request.get_json()
        
        if not data or 'analysis' not in data:
            return jsonify({'error': 'No analysis data provided'}), 400
        
        analysis_results = data['analysis']
        filename = data.get('filename', 'dataset.csv')
        
        # Generate data story slides
        slides = analytics_engine.generate_data_story_slides(analysis_results, filename)
        
        return jsonify({
            'status': 'success',
            'data_story_slides': slides
        })
    
    except Exception as e:
        print(f"Error in generate_story: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'error': f'Story generation failed: {str(e)}'}), 500

@app.route('/api/forecast', methods=['POST'])
def generate_forecast():
    try:
        data = request.get_json()
        
        if not data or 'values' not in data:
            return jsonify({'error': 'No data provided'}), 400
        
        values = data['values']
        periods = data.get('periods', 12)
        column_name = data.get('column_name', 'value')
        
        # Generate forecast using analytics engine
        forecast_results = analytics_engine.generate_advanced_forecast(values, periods, column_name)
        
        return jsonify({
            'status': 'success',
            'forecast': forecast_results
        })
    
    except Exception as e:
        print(f"Error in generate_forecast: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'error': f'Forecast generation failed: {str(e)}'}), 500

if __name__ == '__main__':
    print("Starting Advanced Analytics API...")
    print("Available endpoints:")
    print("- GET  /api/health")
    print("- POST /api/analyze-dataset")
    print("- POST /api/analyze-json")
    print("- POST /api/generate-story")
    print("- POST /api/forecast")
    app.run(debug=True, host='0.0.0.0', port=5000)