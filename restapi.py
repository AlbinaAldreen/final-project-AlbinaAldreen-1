import flask

from flask import jsonify
from flask import request

from sql import DBconnection
from sql import execute_read_query                  #used code from class notes.
from sql import execute_update_query

import creds

#setup an application
app = flask.Flask(__name__)
app.config['DEBUG'] = True

@app.route('/', methods=['GET'])
def home():
    return "<h1> Hello, Welcome to Final Project </h1>"
# Login API with hardcoded credentials
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')


    if username == creds.myCreds.username and password == creds.myCreds.password:
        return jsonify({"message": "Login successful!"}), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401
#Floor Table
# API to get all the floors code help was taken from class notes.
@app.route('/floors/all', methods=['GET'])
def get_all_floors():
    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "SELECT * FROM floors"
    floorrows = execute_read_query(mycon, sql)
    return jsonify(floorrows)

# API to update single floor code help was taken from class notes.
@app.route('/floors/single', methods=['GET'])
def get_single_floor():
    if 'id' not in request.args:
        return 'Error: No ID provided!'
    
    id = int(request.args['id'])
    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "SELECT * FROM floors WHERE id = %s" % id
    floorrows = execute_read_query(mycon, sql)
    return jsonify(floorrows)

#API to insert a new floor code help was taken from class notes.
@app.route('/floors/insert', methods=['POST'])
def insert_floor():
    data = request.get_json()
    level = data['level']
    name = data['name']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "INSERT INTO floors (level, name) VALUES (%s, '%s')" % (level, name)
    execute_update_query(mycon, sql)
    return 'Floor added successfully!'

# API to update a floor code help was taken from class notes.
@app.route('/floors/update', methods=['PUT'])
def update_floor():
    data = request.get_json()
    id = data['id']
    level = data['level']
    name = data['name']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "UPDATE floors SET level = %s, name = '%s' WHERE id = %s" % (level, name, id)
    execute_update_query(mycon, sql)
    return 'Floor updated successfully!'

# API to delete a floor code help was taken from class notes.
@app.route('/floors/delete', methods=['DELETE'])
def delete_floor():
    data = request.get_json()
    id = data['id']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "DELETE FROM floors WHERE id = %s" % id
    execute_update_query(mycon, sql)
    return 'Floor deleted successfully!'

#Rooms Table
# API to get all the rooms code help was taken from class notes.
@app.route('/rooms/all', methods=['GET'])
def get_all_rooms():
    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "SELECT * FROM rooms"
    roomrows = execute_read_query(mycon, sql)
    return jsonify(roomrows)

# API to get a single room code help was taken from class notes.
@app.route('/rooms/single', methods=['GET'])
def get_single_room():
    if 'id' not in request.args:
        return 'Error: No ID provided!'
    
    id = int(request.args['id'])
    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "SELECT * FROM rooms WHERE id = %s" % id
    roomrows = execute_read_query(mycon, sql)
    return jsonify(roomrows)
# API to insert a new room code help was taken from class notes.
@app.route('/rooms/insert', methods=['POST'])
def insert_room():
    data = request.get_json()
    capacity = data['capacity']
    number = data['number']
    floor = data['floor']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "INSERT INTO rooms (capacity, number, floor) VALUES (%s, %s, %s)" % (capacity, number, floor)
    execute_update_query(mycon, sql)
    return 'Room added successfully!'

# API to update a room code help was taken from class notes.
@app.route('/rooms/update', methods=['PUT'])
def update_room():
    data = request.get_json()
    id = data['id']
    capacity = data['capacity']
    number = data['number']
    floor = data['floor']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "UPDATE rooms SET capacity = %s, number = %s, floor = %s WHERE id = %s" % (capacity, number, floor, id)
    execute_update_query(mycon, sql)
    return 'Room updated successfully!'

# API to delete a room code help was taken from class notes.
@app.route('/rooms/delete', methods=['DELETE'])
def delete_room():
    data = request.get_json()
    id = data['id']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "DELETE FROM rooms WHERE id = %s" % id
    execute_update_query(mycon, sql)
    return 'Room deleted successfully!'

#Residents Table
# API to get all the residents code help was taken from class notes.
@app.route('/residents/all', methods=['GET'])
def get_all_residents():
    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "SELECT * FROM residents"
    rows = execute_read_query(mycon, sql)
    return jsonify(rows)

# API to get a single resident code help was taken from class notes.
@app.route('/residents/single', methods=['GET'])
def get_single_resident():
    if 'id' not in request.args:
        return 'Error: No ID provided!'
    
    id = int(request.args['id'])
    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "SELECT * FROM residents WHERE id = %s" % id
    rows = execute_read_query(mycon, sql)
    return jsonify(rows)

# API to insert a new resident code help was taken from class notes.
@app.route('/residents/insert', methods=['POST'])
def insert_resident():
    data = request.get_json()
    fname = data['firstname']
    lname = data['lastname']
    age = data['age']
    room = data['room']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "INSERT INTO residents (firstname, lastname, age, room) VALUES ('%s', '%s', %s, %s)" % (fname, lname, age, room)
    execute_update_query(mycon, sql)
    return 'Resident added successfully!'

# API to update a resident code help was taken from class notes.
@app.route('/residents/update', methods=['PUT'])
def update_resident():
    data = request.get_json()
    id = data['id']
    fname = data['firstname']
    lname = data['lastname']
    age = data['age']
    room = data['room']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "UPDATE residents SET firstname='%s', lastname='%s', age=%s, room=%s WHERE id=%s" % (fname, lname, age, room, id)
    execute_update_query(mycon, sql)
    return 'Resident updated successfully!'

# API to delete a resident code help was taken from class notes.
@app.route('/residents/delete', methods=['DELETE'])
def delete_resident():
    data = request.get_json()
    id = data['id']

    mycreds = creds.myCreds()
    mycon = DBconnection(mycreds.hostname, mycreds.username, mycreds.password, mycreds.database)
    sql = "DELETE FROM residents WHERE id = %s" % id
    execute_update_query(mycon, sql)
    return 'Resident deleted successfully!'

app.run()



