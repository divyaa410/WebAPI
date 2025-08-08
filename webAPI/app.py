from flask import Flask,request,render_template,jsonify
from gtts import gTTS
import os
app=Flask(__name__)
#localhost:5000
# @app.route("/",methods=["GET"])
# def index():
#     return render_template("index.html")
#localhost:5000/viewuser
@app.route("/viewuser",methods=["GET"]) 
def viewuser():
    return "view user called"
@app.route("/adduser",methods=["POST"])
def adduser():
    return "add user called"
@app.route("/updateuser",methods=["PUT"]) 
def updateuser():
    return "update user called" 
#localhost:5000/fetchuser?name="divya"
@app.route("/fetchuser",methods=["GET"])
def fetchuser():
    name=request.args.get("name")
    age=request.args.get("age")
    return jsonify({"name":name,"age":age}) 
@app.route("/deleteuser",methods=["DELETE"]) 
def deleteuser():
    return "delete user called"
    #localhost:5000/adduserdata
    #{"name":"divya","age":"20"}
@app.route("/adduserdata",methods=["POST"])
def adduserdata():
    if request.method=="POST":
        data=request.jsonify
        name=data['name']
        age=data['age']
        return f"welcome{name} age {age}"
@app.route("/voice",methods={"GET","POST"})
def voice():
    audio_file=None
    if request.method=="POST":
        text=request.form.get("text")
        if text:
            tts=gTTS(text)
            audio_path="static/audio"
            filename=os.path.join(audio_path,"output.mp3")
            tts.save(filename)
            audio_file=f"/{filename}"
    return render_template("voice.html",audio_file=audio_file)
if __name__=="__main__":
    app.run(debug=True)
