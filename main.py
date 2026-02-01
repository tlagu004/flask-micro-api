from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome Home. Receive a message at the /hello route or use the /data route to send message"

@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"message":"Hello Guest"}), 200

@app.route('/data', methods=['POST'])
def data():
    if not request.is_json:
        return jsonify({"error":"Request must be in JSON"})
        
    data = request.get_json()
    
    return jsonify({
        "message":"Success",
        "data":data
    }), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)