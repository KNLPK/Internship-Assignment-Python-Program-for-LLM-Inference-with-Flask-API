import ollama
from flask import Flask, request, jsonify

# NAMA MODEL : Ilama2
app = Flask(__name__)
OLLAMA_MODEL = 'llama2' 

@app.route('/inference', methods=['POST'])
def inference():
    
    # Validasi JSON
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400
    
    data = request.get_json()
    
    # Validasi ada isi JSON
    if 'prompt' not in data:
        return jsonify({"error": "Missing 'prompt' key in JSON body"}), 400
    
    prompt_text = data['prompt']
    
    # Validasi tidak kosong
    if not prompt_text:
        return jsonify({"error": "Prompt cannot be empty"}), 400
    
    # Template Code panggil Ollama
    response = ollama.generate(model=OLLAMA_MODEL, prompt=prompt_text, stream=False)
    return jsonify({"response": response['response']})

if __name__ == '__main__':
    print("Flask API running on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)