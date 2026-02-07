from flask import Flask, render_template
import os , requests

app = Flask(__name__)

PORT=os.getenv('PORT', 3000)

Backend_url = os.getenv('BACKEND_URL', 'http://localhost:5000')

@app.route('/')
def index():
	response = requests.get(f"{Backend_url}/api/get")
	data = response.json()
	env=dict(os.environ)

	return render_template('index.html', env=env, data=data['data'])

if __name__ == '__main__':
	app.run(debug=True, host='0.0.0.0', port=PORT)