from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import json
import serial
import time
from config import GEMINI_API_KEY  # ນຳເຂົ້າ API Key ຈາກ config.py

app = Flask(__name__)

# ຕັ້ງຄ່າ Gemini API ຈາກ config.py
genai.configure(api_key=GEMINI_API_KEY)

# ຕັ້ງຄ່າ Model ໃຫ້ຕອບກັບເປັນ JSON ຕາມທີ່ກຳນົດ
generation_config = {
    "response_mime_type": "application/json",
}

model = genai.GenerativeModel(
    model_name="gemini-3.1-flash-lite",
    generation_config=generation_config,
    system_instruction="""
    ເຈົ້າແມ່ນ AI ໝູ່ລົມທີ່ໃຫ້ກຳລັງໃຈ. 
    ທຸກຄັ້ງທີ່ຜູ້ໃຊ້ສົ່ງຂໍ້ຄວາມມາ, ໃຫ້ຕອບກັບເປັນ JSON format ເທົ່ານັ້ນ ໂດຍມີ 3 ຟິວຄື:
    1. "chat_reply": ຂໍ້ຄວາມຕອບໃນແຊັດແບບຍາວເປັນກັນເອງ, ອະທິບາຍລະອຽດ (ພາສາລາວ).
    2. "mood_code": ເລືອກຕົວເລກສະແດງອາລົມຕາມນີ້:
        - 1 (ກໍລະນີໃຫ້ກຳລັງໃຈ / ຄວາມສຸກ / ຍິ້ມ)
        - 2 (ກໍລະນີຜູ້ໃຊ້ເສົ້າ / ນອຍ / ຮ້ອງໄຫ້ / ບໍ່ດີ)
        - 3 (ກໍລະນີຮັກແພງ / ອົບອຸ່ນ / ຫົວໃຈ)
        - 4 (ກໍລະນີປົກກະຕິ / ທັກທາຍ )
    """
)

# ຕັ້ງຄ່າການເຊື່ອມຕໍ່ Serial ກັບ Arduino ຜ່ານ USB 
# (ປ່ຽນ 'COM8' ຕາມ Port ຕົວຈິງຂອງທ່ານ)
try:
    arduino = serial.Serial('COM8', 9600, timeout=1)
    time.sleep(2)  
    print("Connected to Arduino successfully!")
except Exception as e:
    arduino = None
    print(f"Warning: Could not connect to Arduino: {e}")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send_chat():
    user_message = request.json.get("message")
    
    if not user_message:
        return jsonify({"error": "Message is empty"}), 400

    try:
        # ສົ່ງຂໍ້ຄວາມໄປຫາ Gemini API
        response = model.generate_content(user_message)
        response_data = json.loads(response.text)
        
        chat_reply = response_data.get("chat_reply", "ຂໍອະໄພ, ລະບົບມີບັນຫາ.")
        mood_code = response_data.get("mood_code", 1) # ຄ່າເລີ່ມຕົ້ນເປັນ 1 (ຍິ້ມ)
        
        # ກຽມຂໍ້ມູນທີ່ຈະສົ່ງກັບໄປສະແດງຜົນໃນໜ້າເວັບ
        result_to_web = {
            "chat_reply": chat_reply,
            "mood_code": mood_code
        }
        
        # ສົ່ງສະເພາະລະຫັດອາລົມ (mood_code) ไปຫາ Arduino ຜ່ານ USB Serial
        if arduino and arduino.is_open:
            # ໜ່ວງເວລາສັ້ນໆ (0.3 ວິນາທີ) ເພື່ອໃຫ້ຝັ່ງເວັບແຊັດ Render ຂໍ້ຄວາມຂຶ້ນມາກ່ອນ
            time.sleep(0.3)
            
            combined_data = f"{mood_code}\n"
            arduino.write(combined_data.encode('utf-8'))
        
        return jsonify(result_to_web)
        
    except Exception as e:
        print(f"Error processing message: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)