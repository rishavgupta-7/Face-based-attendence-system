from flask import Flask
import subprocess

app1 = Flask(__name__)
app2 = Flask(__name__, template_folder='templates')

@app1.route('/')
def index1():
    return open('interface.html').read()

@app2.route('/')
def index2():
    return open('index.html').read()

@app1.route('/run/<script_name>')
def run_script1(script_name):
    try:
        subprocess.run(['python', f'{script_name}.py'], check=True)
        return 'Script executed successfully!'
    except Exception as e:
        return str(e)

@app2.route('/run/<script_name>')
def run_script2(script_name):
    try:
        subprocess.run(['python', f'{script_name}.py'], check=True)
        return 'Script executed successfully!'
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app1.run(debug=True, port=3000)
    app2.run(debug=True, port=5000)
