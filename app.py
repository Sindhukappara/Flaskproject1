from flask import Flask
app=Flask(__name__)
@app.route('/',methods=['Get'])
def name():
    return ['hi i am sindhu']
@app.route('/second',methods=['Get'])
def city():
    return '<center><u>i am from ongole</u></center>'
app.run()