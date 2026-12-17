# Exercice 4.3

```python
import json
from flask import Flask
app = Flask("test")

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
    app.run()
```

```yaml
info:
  title: APIFlask
  version: 0.1.0
tags: []
paths:
  /:
    get:
      parameters: []
      responses:
        "200":
          content:
            application/json:
              schema: {}
          description: Successful response
      summary: Hello World
  /machines:
    get:
      parameters: []
      responses:
        "200":
          content:
            application/json:
              schema: {}
          description: Successful response
      summary: Test
  /machines/{id}:
    get:
      parameters:
        - in: path
          name: id
          schema:
            type: integer
          required: true
      responses:
        "200":
          content:
            application/json:
              schema: {}
          description: Successful response
        "404":
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/HTTPError"
          description: Not found
      summary: Get Machine
openapi: 3.1.0
components:
  schemas:
    HTTPError:
      properties:
        detail:
          type: object
        message:
          type: string
      type: object
```
