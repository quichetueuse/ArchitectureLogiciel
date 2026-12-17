import json

from apiflask import APIFlask
from flask import Flask

app = APIFlask(__name__)
app.config['SPEC_FORMAT'] = 'yaml'

machines = [{'id': 1, 'name': 'Machine1', 'pression': 30}, {'id': 2, 'name': 'Machine2', 'pression': 54}, {'id': 3, 'name': 'Machine3', 'pression': 250}]

@app.route('/')
def hello_world():
    return 'Hello World'


@app.route('/machines')
def test():
    return json.dumps(machines), 200, {'Content-Type': 'application/json'}

@app.route('/machines/<int:id>')
def get_machine(id):
    if not id:
        return "Invalid id", 400
    machine = [machine for machine in machines if machine['id'] == id]
    if not machine:
        return "Not found", 404
    return json.dumps(machine), 200, {'Content-Type': 'application/json'}


if __name__ == '__main__':
    print(app.spec)
    app.run(debug=True, host='0.0.0.0')