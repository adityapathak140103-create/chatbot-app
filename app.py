# # from flask import Flask, render_template, request, jsonify
# # import pickle
# # import numpy as np
# # import requests

# # app = Flask(__name__)

# # # Load model
# # rf_model = pickle.load(open("model.pkl", "rb"))

# # # Encoding functions (same as your notebook)
# # def encode_response(val):
# #     return 1 if val.lower() == "yes" else 0

# # def encode_age(age):
# #     if age == "20-25": return 1
# #     elif age == "25-30": return 2
# #     elif age == "30-35": return 3
# #     elif age == "35-40": return 4
# #     else: return 0


# # @app.route('/')
# # def home():
# #     return render_template("index.html")


# # @app.route('/predict', methods=['POST'])
# # def predict():

# #     # Get inputs from form
# #     age = request.form['age']
# #     sad = encode_response(request.form['sad'])
# #     irritable = encode_response(request.form['irritable'])
# #     sleep = encode_response(request.form['sleep'])
# #     conc = encode_response(request.form['conc'])
# #     appi = encode_response(request.form['appetite'])
# #     anx = encode_response(request.form['anx'])
# #     guilt = encode_response(request.form['guilt'])
# #     bond = encode_response(request.form['bond'])

# #     age_val = encode_age(age)

# #     features = np.array([[age_val, sad, irritable, sleep, conc, appi, anx, guilt, bond]])

# #     pred = rf_model.predict(features)[0]
# #     prob = rf_model.predict_proba(features)[0][1]

# #     # Convert into Low / Medium / High
# #     if prob < 0.3:
# #         level = "Low"
# #     elif prob < 0.7:
# #         level = "Medium"
# #     else:
# #         level = "High"

# #     # Routing
# #     if level == "Medium":
# #         return render_template("chat.html", level=level)

# #     elif level == "High":
# #         return render_template("result.html", level=level,
# #                                message="⚠️ Please consult a mental health professional.")

# #     else:
# #         return render_template("result.html", level=level,
# #                                message="😊 You are doing well. Stay positive!")


# # # Chat route (Ollama)
# # @app.route('/chat', methods=['POST'])
# # def chat():
# #     user_msg = request.json['message']

# #     # Safety
# #     if "suicide" in user_msg.lower():
# #         return jsonify({"response": "Please contact a trusted person or professional immediately."})

# #     prompt = f"""
# # You are a calm, supportive maternal mental health assistant.
# # Be empathetic. Do not diagnose.

# # User: {user_msg}
# # Assistant:
# # """

# #     try:
# #         res = requests.post(
# #             "http://localhost:11434/api/generate",
# #             json={"model": "llama3:8b", "prompt": prompt, "stream": False}
# #         )
# #         reply = res.json()['response']
# #     except:
# #         reply = "⚠️ Ollama not running. Please start it."

# #     return jsonify({"response": reply})


# # if __name__ == "__main__":
# #     app.run(debug=True)




# from flask import Flask, render_template, request, jsonify
# import pickle
# import numpy as np
# import requests
# import random

# app = Flask(__name__)

# # Load model
# rf_model = pickle.load(open("model.pkl", "rb"))
# # -------------------------------
# # Encoding Functions
# # -------------------------------
# def encode_response(val):
#     return 1 if val.lower() == "yes" else 0

# def encode_age(age):
#     if age == "20-25": return 1
#     elif age == "25-30": return 2
#     elif age == "30-35": return 3
#     elif age == "35-40": return 4
#     else: return 0


# # -------------------------------
# # Routes
# # -------------------------------

# @app.route('/')
# def home():
#     return render_template("index.html")


# @app.route('/predict', methods=['POST'])
# # # def predict():

# #     age = request.form['age']
# #     sad = encode_response(request.form['sad'])
# #     irritable = encode_response(request.form['irritable'])
# #     sleep = encode_response(request.form['sleep'])
# #     conc = encode_response(request.form['conc'])
# #     appi = encode_response(request.form['appetite'])
# #     anx = encode_response(request.form['anx'])
# #     guilt = encode_response(request.form['guilt'])
# #     bond = encode_response(request.form['bond'])

# #     age_val = encode_age(age)

# #     features = np.array([[age_val, sad, irritable, sleep, conc, appi, anx, guilt, bond]])

# #     pred = rf_model.predict(features)[0]
# #     prob = rf_model.predict_proba(features)[0][1]

# #     # Convert probability into level
# #     if prob < 0.3:
# #         level = "Low"
# #     elif prob < 0.7:
# #         level = "Medium"
# #     else:
# #         level = "High"

# #     if level == "Medium":
# #         return render_template("chat.html", level=level)

# #     elif level == "High":
# #         return render_template(
# #             "result.html",
# #             level=level,
# #             message=" Please consult a mental health professional."
# #         )

# #     else:
# #         return render_template(
# #             "result.html",
# #             level=level,
# #             message="😊 You are doing well. Stay positive!"
# #         )

# def predict():

#     age = request.form['age']
#     sad = encode_response(request.form['sad'])
#     irritable = encode_response(request.form['irritable'])
#     sleep = encode_response(request.form['sleep'])
#     conc = encode_response(request.form['conc'])
#     appi = encode_response(request.form['appetite'])
#     anx = encode_response(request.form['anx'])
#     guilt = encode_response(request.form['guilt'])
#     bond = encode_response(request.form['bond'])

#     age_val = encode_age(age)

#     features = np.array([[age_val, sad, irritable, sleep, conc, appi, anx, guilt, bond]])

#     pred = rf_model.predict(features)[0]
#     prob = rf_model.predict_proba(features)[0][1]

#     # 🔹 Convert probability into level
#     if prob < 0.3:
#         level = "Low"
#     elif prob < 0.7:
#         level = "Medium"
#     else:
#         level = "High"

#     # 🔥 FINAL FLOW
#     if level == "Low":
#         return render_template(
#             "result.html",
#             level=level,
#             message="😊 It's normal. Try to change your routine and take care of yourself."
#         )

#     elif level == "Medium":
#         return render_template("chat.html", level=level)

#     elif level == "High":
#         return render_template(
#             "result.html",
#             level=level,
#             message="⚠️ Please consult a doctor or mental health professional as soon as possible."
#         )
# # -------------------------------
# # Chatbot Route (STRICT DOMAIN + FOLLOW UPS)
# # -------------------------------
# @app.route('/chat', methods=['POST'])
# def chat():
#     user_msg = request.json['message'].lower()

#         # More flexible domain detection
#     allowed_keywords = [
#         "sad", "stress", "anxiety", "depression", "mental",
#         "feeling", "sleep", "guilt", "emotion", "baby",
#         "mother", "mood", "tired", "overwhelmed",
#         "panic", "fear", "lonely", "cry",
#         "postpartum", "post partum", "delivery", "after birth",
#         "newborn", "parenting", "motherhood"
#     ]

#     # Allow casual conversation words
#     casual_keywords = [
#         "hi", "hello", "hey", "help", "problem", "not feeling good",
#         "i am not okay", "talk", "need help"
#     ]

#     # Block only clearly unrelated topics
#     blocked_keywords = [
#         "python", "code", "cricket", "movie", "ipl", "football",
#         "programming", "ai model", "data science", "who is"
#     ]

#     # ❌ Block unrelated queries
#     if any(word in user_msg for word in blocked_keywords):
#         return jsonify({
#             "response": "I am unable to provide you the information this is away from the domain",
#             "followups": []
#         })

#     # 🚨 Crisis safety
#     if "suicide" in user_msg or "kill myself" in user_msg:
#         return jsonify({
#             "response": "I'm really sorry you're feeling this way. Please talk to a trusted person or a mental health professional immediately.",
#             "followups": []
#         })

#     # Therapist prompt
#     prompt = f"""
# You are a professional maternal mental health assistant specializing in postpartum depression.

# Your role:
# - Help mothers dealing with emotional and mental health challenges after childbirth.
# - Support topics like sadness, anxiety, stress, bonding issues, sleep problems, and mood changes.

# Rules:
# - Be empathetic and supportive.
# - Allow normal conversation (greetings, general feelings).
# - If user message is slightly related to mental health, guide conversation toward emotional well-being.
# - If clearly unrelated (like coding, sports, movies), respond:
# "I am unable to provide you the information this is away from the domain"

# - Do NOT give medical diagnosis.
# - Keep answers simple and human-like.

# User: {user_msg}
# Assistant:
# """

#     try:
#         res = requests.post(
#             "http://localhost:11434/api/generate",
#             json={
#             "model": "llama3:8b",
#                 #"model":"mistral",
#                 "prompt": prompt,
#                 "stream": False
#             }
#         )

#         reply = res.json().get("response", "").strip()

#         if not reply:
#             reply = "I'm here to listen. Can you tell me more about how you're feeling?"

#     except:
#         reply = "⚠️ Ollama not running. Please start it using 'ollama run llama3:8b'"

#     # 🔹 Follow-up questions
#     follow_ups = [
#         "Would you like to share more about that?",
#         "How long have you been feeling this way?",
#         "What do you think is causing these feelings?",
#         "Have you talked to someone about this?",
#         "What usually helps you cope in such situations?"
#     ]

#     return jsonify({
#         "response": reply,
#         "followups": random.sample(follow_ups, 2)
#     })


# # -------------------------------
# # Run App
# # -------------------------------
# if __name__ == "__main__":
#     app.run(debug=True)


# # # ollama dowload : https://ollama.com/download

# # # ollama pull llama3:8b : pull the ollama
# # # ollama run llama3:8b : run the ollma 








# # from flask import Flask, render_template, request, jsonify
# # import pickle
# # import numpy as np
# # import requests
# # import random
# # import os
# # import time
# # from dotenv import load_dotenv

# # # Load env variables
# # load_dotenv()

# # app = Flask(__name__)

# # # Load model
# # rf_model = pickle.load(open("model.pkl", "rb"))

# # # -------------------------------
# # # Encoding Functions
# # # -------------------------------
# # def encode_response(val):
# #     return 1 if val.lower() == "yes" else 0

# # def encode_age(age):
# #     if age == "20-25": return 1
# #     elif age == "25-30": return 2
# #     elif age == "30-35": return 3
# #     elif age == "35-40": return 4
# #     else: return 0


# # # -------------------------------
# # # Routes
# # # -------------------------------
# # @app.route('/')
# # def home():
# #     return render_template("index.html")


# # @app.route('/predict', methods=['POST'])
# # def predict():

# #     age = request.form['age']
# #     sad = encode_response(request.form['sad'])
# #     irritable = encode_response(request.form['irritable'])
# #     sleep = encode_response(request.form['sleep'])
# #     conc = encode_response(request.form['conc'])
# #     appi = encode_response(request.form['appetite'])
# #     anx = encode_response(request.form['anx'])
# #     guilt = encode_response(request.form['guilt'])
# #     bond = encode_response(request.form['bond'])

# #     age_val = encode_age(age)

# #     features = np.array([[age_val, sad, irritable, sleep, conc, appi, anx, guilt, bond]])

# #     prob = rf_model.predict_proba(features)[0][1]

# #     if prob < 0.3:
# #         level = "Low"
# #     elif prob < 0.7:
# #         level = "Medium"
# #     else:
# #         level = "High"

# #     if level == "Low":
# #         return render_template(
# #             "result.html",
# #             level=level,
# #             message="😊 It's normal. Try to change your routine and take care of yourself."
# #         )

# #     elif level == "Medium":
# #         return render_template("chat.html", level=level)

# #     elif level == "High":
# #         return render_template(
# #             "result.html",
# #             level=level,
# #             message="⚠️ Please consult a doctor or mental health professional as soon as possible."
# #         )


# # # -------------------------------
# # # Chatbot Route (FIXED API)
# # # -------------------------------
# # @app.route('/chat', methods=['POST'])
# # def chat():

# #     user_msg = request.json['message'].lower()

# #     # ❌ Block unrelated topics
# #     blocked_keywords = [
# #         "python", "code", "cricket", "movie",
# #         "ipl", "football", "programming", "data science"
# #     ]

# #     if any(word in user_msg for word in blocked_keywords):
# #         return jsonify({
# #             "response": "I am unable to provide you the information this is away from the domain",
# #             "followups": []
# #         })

# #     # 🚨 Crisis safety
# #     if "suicide" in user_msg or "kill myself" in user_msg:
# #         return jsonify({
# #             "response": "I'm really sorry you're feeling this way. Please consult a mental health professional immediately.",
# #             "followups": []
# #         })

# #     # ✅ STABLE MODEL (WORKS RELIABLY)
# #     API_URL = "https://router.huggingface.co/hf-inference/models/google/flan-t5-base"

# #     headers = {
# #         "Authorization": f"Bearer {os.getenv('HF_API_KEY')}"
# #     }

# #     # ✅ KEEP YOUR PROMPT EXACTLY SAME
# #     prompt = f"""
# # You are a professional maternal mental health assistant specializing in postpartum depression.

# # Your role:
# # - Help mothers dealing with emotional and mental health challenges after childbirth.
# # - Support topics like sadness, anxiety, stress, bonding issues, sleep problems, and mood changes.

# # Rules:
# # - Be empathetic and supportive.
# # - Allow normal conversation (greetings, general feelings).
# # - If user message is slightly related to mental health, guide conversation toward emotional well-being.
# # - If clearly unrelated (like coding, sports, movies), respond:
# # "I am unable to provide you the information this is away from the domain"

# # - Do NOT give medical diagnosis.
# # - Keep answers simple and human-like.
# # - Avoid repeating generic sentences.

# # User: {user_msg}
# # Assistant:
# # """

# #     try:
# #         response = requests.post(
# #             API_URL,
# #             headers=headers,
# #             json={"inputs": prompt}
# #         )

# #         print("Status:", response.status_code)
# #         print("Response:", response.text)

# #         output = response.json()

# #         if isinstance(output, list) and len(output) > 0:
# #             reply = output[0].get("generated_text", "").strip()

# #             if "Assistant:" in reply:
# #                 reply = reply.split("Assistant:")[-1].strip()
# #         else:
# #             reply = "I'm here to support you. Can you share more about how you're feeling?"

# #     except Exception as e:
# #         print("Error:", e)
# #         reply = "⚠️ API error. Please try again."

# #     return jsonify({
# #         "response": reply,
# #         "followups": [
# #             "Would you like to share more about that?",
# #             "How long have you been feeling this way?"
# #         ]
# #     })


# # # -------------------------------
# # # Run App
# # # -------------------------------
# # if __name__ == "__main__":
# #     app.run(debug=True)


















from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import random
from groq import Groq

app = Flask(__name__)


import os
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# Load model
rf_model = pickle.load(open("model.pkl", "rb"))

# -------------------------------
# Encoding Functions
# -------------------------------
def encode_response(val):
    return 1 if val.lower() == "yes" else 0

def encode_age(age):
    if age == "20-25": return 1
    elif age == "25-30": return 2
    elif age == "30-35": return 3
    elif age == "35-40": return 4
    else: return 0


# -------------------------------
# Routes
# -------------------------------

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    age = request.form['age']
    sad = encode_response(request.form['sad'])
    irritable = encode_response(request.form['irritable'])
    sleep = encode_response(request.form['sleep'])
    conc = encode_response(request.form['conc'])
    appi = encode_response(request.form['appetite'])
    anx = encode_response(request.form['anx'])
    guilt = encode_response(request.form['guilt'])
    bond = encode_response(request.form['bond'])

    age_val = encode_age(age)

    features = np.array([[age_val, sad, irritable, sleep, conc, appi, anx, guilt, bond]])

    pred = rf_model.predict(features)[0]
    prob = rf_model.predict_proba(features)[0][1]

    # Convert probability into level
    if prob < 0.3:
        level = "Low"
    elif prob < 0.7:
        level = "Medium"
    else:
        level = "High"

    if level == "Low":
        return render_template(
            "result.html",
            level=level,
            message="😊 It's normal. Try to change your routine and take care of yourself."
        )

    elif level == "Medium":
        return render_template("chat.html", level=level)

    elif level == "High":
        return render_template(
            "result.html",
            level=level,
            message="⚠️ Please consult a doctor or mental health professional as soon as possible."
        )


# -------------------------------
# Chatbot Route (Groq Integrated)
# -------------------------------
@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json['message'].lower()

    # Allowed & blocked keywords
    blocked_keywords = [
        "python", "code", "cricket", "movie", "ipl", "football",
        "programming", "ai model", "data science", "who is"
    ]

    if any(word in user_msg for word in blocked_keywords):
        return jsonify({
            "response": "I am unable to provide you the information this is away from the domain",
            "followups": []
        })

    # 🚨 Crisis safety
    if "suicide" in user_msg or "kill myself" in user_msg:
        return jsonify({
            "response": "I'm really sorry you're feeling this way. Please talk to a trusted person or a mental health professional immediately.",
            "followups": []
        })

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": """
You are a professional maternal mental health assistant specializing in postpartum depression.

Rules:
- Be empathetic and supportive
- Allow normal conversation
- Redirect unrelated queries politely
- Do NOT give medical diagnosis
- Keep answers simple and human-like
"""
                },
                {"role": "user", "content": user_msg}
            ],
            temperature=0.7
        )

        reply = response.choices[0].message.content.strip()

        if not reply:
            reply = "I'm here to listen. Can you tell me more about how you're feeling?"

    except Exception as e:
        reply = f"⚠️ Groq API error: {str(e)}"

    # Follow-up questions
    follow_ups = [
        "Would you like to share more about that?",
        "How long have you been feeling this way?",
        "What do you think is causing these feelings?",
        "Have you talked to someone about this?",
        "What usually helps you cope in such situations?"
    ]

    return jsonify({
        "response": reply,
        "followups": random.sample(follow_ups, 2)
    })


# -------------------------------
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)