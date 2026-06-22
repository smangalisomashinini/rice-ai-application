
#--------------------------
from flask import Flask, request, jsonify
from flask_cors import CORS

from dotenv import load_dotenv

import os
import cv2
import numpy as np
import io


from ultralytics import YOLO
from langchain_openai import ChatOpenAI


# Load .env variables
load_dotenv()


app = Flask(__name__)

CORS(app)


# Load YOLO model
model = YOLO("assets/best.pt")


# chatbot memory
chat_history = []



def inference(image):

    results = model(image)

    names = results[0].names

    class_id = results[0].probs.top1

    label = names[class_id]


    return label




def ask_bot(message):


    if "N_Deficiency" in message:

        return """
Nitrogen deficiency detected.

Symptoms:
- Yellowing of older rice leaves
- Slow plant growth
- Weak crop development


Effect:
Nitrogen shortage reduces chlorophyll production,
causing poor photosynthesis and reduced yield.


Recommendation:
Apply nitrogen fertilizer such as urea.
Maintain proper soil management and monitor plant growth.
"""


    elif "P_Deficiency" in message:


        return """
Phosphorus deficiency detected.

Symptoms:
- Dark green leaves
- Poor root development
- Slow maturity


Recommendation:
Apply phosphorus fertilizer and improve soil availability.
"""


    elif "K_Deficiency" in message:


        return """
Potassium deficiency detected.

Symptoms:
- Yellow/brown leaf edges
- Weak stems


Recommendation:
Apply potassium fertilizer and improve nutrient balance.
"""


    else:


        return """
The plant appears healthy.

Continue good farming practices and monitor nutrient levels.
"""





@app.route("/")
def home():

    return jsonify(
        {
            "message":"Rice AI Backend Running"
        }
    )




@app.route("/upload", methods=["POST"])
def upload():


    if "file" not in request.files:

        return jsonify(
            {
                "error":"No file uploaded"
            }
        ),400



    file=request.files["file"]



    image_bytes=file.read()


    data=np.frombuffer(
        image_bytes,
        np.uint8
    )


    img=cv2.imdecode(
        data,
        cv2.IMREAD_COLOR
    )



    label=inference(img)



    prompt=f"""
You are a rice farming assistant.

Detected deficiency:
{label}


Explain:

1. Symptoms
2. Effect on rice growth
3. Treatment recommendations

"""



    information=ask_bot(prompt)



    return jsonify(
        {
            "label":label,
            "info":information
        }
    )







@app.route("/chat", methods=["POST"])
def chat():


    data=request.json


    message=data["message"]


    response=ask_bot(message)



    return jsonify(
        {
            "response":response
        }
    )







if __name__=="__main__":

    app.run(
        host="0.0.0.0",
        port=50000,
        debug=True
    )