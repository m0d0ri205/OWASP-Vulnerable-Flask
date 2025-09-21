from flask import Flask, request, render_template, jsonify
import base64
import os

app = Flask(__name__, static_url_path='/static')


with open("flag.txt", "r") as f:
    FLAG = f.read().strip()



@app.route("/", methods=["GET", "POST"])
def index():
    return render_template('index.html')



if __name__ == "__main__":
    # 디버그 모드 활성화
    app.run(host="0.0.0.0", port=5000)