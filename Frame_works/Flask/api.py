# PUT and DELETE ---HTTP VERBS
# Working with APIS ---JSON

from flask import Flask,request,jsonify

#WSGI
app=Flask(__name__)

# Initial list

items=[
    {'ID':1,
    'Description':'This is item1',
    'name':'Item1'
    },
    {'ID':2,
    'Description':'This is item2',
    'name':'Item2'
    }
]

@app.route('/')
def homepage():
    return 'Welcome to the todo api'

# GET to retrieve all the items'
@app.route('/items',methods=['GET'])
def get_items():
    return jsonify(items)

# Using GET to retrieve an item by ID
@app.route('/items/<int:item_id>',methods=['GET'])
def get_item(item_id):
    item=next((item for item in items if item['ID']==item_id),None)
    if item is None:
        return jsonify({"error":"Item not found"}),404
    return jsonify(item)

# Using POST to add a new item
@app.route('/items',methods=['POST'])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({'error': 'Bad request, name is required'}), 400
    new_item={
        'ID':len(items)+1 if items else 1,
        'Description':request.json['Description'],
        'name':request.json['name']
    }
    items.append(new_item)
    return jsonify(items),201

# Use of PUT to update an existing element
@app.route('/items/<int:item_id>',methods=['PUT'])
def update_item(item_id):
    if not request.json:
        return jsonify({"error": "Bad request"}), 400
    item=next((item for item in items if item['ID']==item_id),None)
    if item is None:
        return jsonify({"error":"Item not found"})
    item['name']=request.json.get('name',item['name'])
    item['Description']=request.json.get('Description',item['Description'])
    return jsonify(item)

# Use of DELETE to delete an existing element
@app.route('/items/<int:item_id>',methods=['DELETE'])
def delete(item_id):
    item=next((item for item in items if item['ID']==item_id),None)
    if item is None:
        return jsonify({"error":"Item not found"}),404
    items.remove(item)
    return jsonify({"message": f"Item {item_id} deleted"}), 200


if __name__=='__main__':
    app.run(debug=True)