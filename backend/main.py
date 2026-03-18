import os
import shutil
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename

from backend.extractors.extractor import extract_text
from backend.nlp.cleaner import clean_text
from backend.nlp.skills_extractor import extract_skills
from backend.matcher.matcher import calculate_match_score

app = Flask(__name__)
CORS(app)

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), 'uploads')
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.route("/", methods=["GET"])
def read_root():
    return jsonify({"message": "Welcome to the Resume Parser and Job Matching API!"})

@app.route("/parse", methods=["POST"])
def parse_resume():
    if 'resume' not in request.files:
        return jsonify({"detail": "No resume file provided"}), 400
        
    resume_file = request.files['resume']
    job_description = request.form.get('job_description', '')
    
    if resume_file.filename == '':
        return jsonify({"detail": "No selected file"}), 400
        
    filename = secure_filename(resume_file.filename)
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    try:
        resume_file.save(file_path)
        
        # 1. Extract Text
        raw_resume_text = extract_text(file_path)
        
        # 2. Clean Text
        cleaned_resume = clean_text(raw_resume_text)
        cleaned_jd = clean_text(job_description)
        
        # 3. Extract Skills
        found_skills = extract_skills(cleaned_resume)
        
        # 4. Calculate Score
        match_result = calculate_match_score(cleaned_resume, cleaned_jd)
        
        return jsonify({
            "filename": filename,
            "extracted_skills": found_skills,
            "match_percentage": match_result["match_percentage"],
            "fit_category": match_result["fit_category"]
        })
        
    except ValueError as e:
        return jsonify({"detail": str(e)}), 400
    except Exception as e:
        return jsonify({"detail": f"Internal Server Error: str({e})"}), 500
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
