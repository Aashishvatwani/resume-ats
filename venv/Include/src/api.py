from flask import Flask, request, jsonify
# Assume the functions clean_text and calculate_similarity_score are in this file

app = Flask(__name__)

@app.route('/predict_score', methods=['POST'])
def predict_score():
    data = request.get_json()
    
    if not data or 'job_description' not in data or 'resume' not in data:
        return jsonify({'error': 'Missing job_description or resume in request body'}), 400

    jd = data['job_description']
    resume = data['resume']
    
    # Calculate the score
    score = calculate_similarity_score(jd, resume)
    
    # You can also add logic here to find missing keywords
    # (Find words in cleaned_jd that are not in cleaned_resume)
    
    return jsonify({
        'ats_score': score,
        'message': f'The resume has a {score}% match with the job description.'
    })

if __name__ == '__main__':
    app.run(debug=True)