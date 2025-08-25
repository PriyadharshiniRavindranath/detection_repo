from flask import Flask, request, jsonify
import tensorflow as tf
import numpy as np

app = Flask(__name__)

model = tf.keras.models.load_model(r'C:\Users\HP\Plant.h5')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    input_data = np.array(data[
    'aloevera'],  
    data['banana'], 
    data['bilimbi'],
    data['cantaloupe'], 
    data['cassava'],
    data['coconut'],
    data['corn'],
    data['cucumber'],
    data['curcuma'],
    data['eggplant'],
    data['galangal'],
    data['ginger'],
    data['guava'],
    data['kale'],
    data['longbeans'],
    data['mango'],
    data['melon'],
    data['orange'],
    data['paddy'],
    data['papaya'],
    data['peperchili'],
    data['pineapple'],
    data['pomelo'],
    data['shallot'],
    data['soybeans'],
    data['spinach'],
    data['sweetpotatoes'],
    data['tobacco'],
    data['waterapple'],
    data['watermelon'

])
    
    prediction = model.predict(input_data)
    output = {'prediction': prediction.tolist()}

    return jsonify(output)

if __name__ == '__main__':
    app.run(debug=True)