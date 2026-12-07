from flask import Flask, render_template, request, jsonify
from analyzer import analyze
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024
@app.get('/')
def home(): return render_template('index.html')
@app.post('/api/analyze')
def run_analysis():
    data = request.get_json(silent=True)
    if not isinstance(data,dict) or not isinstance(data.get('text'),str):
        return jsonify(error='Provide log text.'),400
    return jsonify(analyze(data['text']))
@app.errorhandler(413)
def too_large(error): return jsonify(error='Input exceeds 2 MB.'),413
if __name__ == '__main__': app.run()
