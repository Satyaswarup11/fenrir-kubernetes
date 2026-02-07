from flask import Flask, render_template, jsonify
import os
from connections import coll

app = Flask(__name__)

PORT=os.getenv('PORT', 5000)

@app.route('/')
def index():
	
    return jsonify({"message": "Hello from the backend!"})

@app.route('/api/get')
def api():
    names= coll.find()
    result=[]
    for name in names:
        result.append(name['value'])
    result = { 'data': result }
    return jsonify(result)

@app.route('/api/add/<name>')
def add(name):
    coll.insert_one({'value': name})
    return jsonify({"message": f"Added {name} to the database."})
     
    
if __name__ == '__main__':
	app.run(debug=True, host='0.0.0.0', port=PORT)