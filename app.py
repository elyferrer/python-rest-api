from flask import Flask
from flask_cors import CORS
import pymongo

connection_url = 'MONGO_URI=mongodb+srv://jollycasfer_db_user:1wwI8Dso9xtJzNYc@characters.h0wcxyl.mongodb.net/?appName=characters'
app = Flask(__name__)
client = pymongo.MongoClient(connection_url)

Database = client.get_database('python_api')

SampleTable = Database.stories

if __name__ == '__main__':
    app.run(debug=True)