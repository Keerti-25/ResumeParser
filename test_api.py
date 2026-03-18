import subprocess
import time
import requests
import json
import os
import sys

print("Starting Flask server...")
venv_python = r"C:\Users\Keerti Ashok\OneDrive\Desktop\ResumeParser\venv\Scripts\python.exe"

server_process = subprocess.Popen(
    [venv_python, "-m", "backend.main"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    cwd=r"C:\Users\Keerti Ashok\OneDrive\Desktop\ResumeParser"
)

time.sleep(5) # Wait for server to start

# Create test document
file_path = "valid_test_resume.docx"
import docx
doc = docx.Document()
doc.add_heading('John Doe - Software Engineer', 0)
doc.add_paragraph('Skills: Python, React, SQL, Java, Machine Learning, FastAPI.')
doc.add_paragraph('Experience: Built scalable web APIs using Django and FastAPI.')
doc.add_paragraph('Education: BSc Computer Science')
doc.save(file_path)

print("Sending request to API...")
url = "http://localhost:8000/parse"
job_description = "We are looking for a backend engineer proficient in Python and React. Experience with SQL and FastAPI is strongly desired. Machine Learning knowledge is a plus."

try:
    with open(file_path, 'rb') as f:
        response = requests.post(
            url, 
            data={'job_description': job_description}, 
            files={'resume': (file_path, f, 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')}
        )
        print(f"Status Code: {response.status_code}")
        try:
            print(json.dumps(response.json(), indent=2))
        except:
            print(response.text)
            
except Exception as e:
    print(f"Failed: {e}")
finally:
    server_process.terminate()
    out, err = server_process.communicate()
    # If the response failed or returned an error, print the server logs to debug
    if 'response' not in locals() or response.status_code != 200:
        print("\n--- SERVER STDOUT ---")
        print(out.decode('utf-8'))
        print("\n--- SERVER STDERR ---")
        print(err.decode('utf-8'))
        
    if os.path.exists(file_path):
        os.remove(file_path)
    print("Done Testing.")
