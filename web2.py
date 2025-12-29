from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def index():
   return render_template("index.html")

if __name__ == '__main__':
   app.run(debug = True)

@app.route("/inputnama")
def index2():
    return render_template("index2.html")
@app.route("/inputnama")
def index3():
    name= request.args.get("nm","Flask 2")
    return render_template("index3.html",name1=name)
if __name__ ==  '__main__':
    app.run(debug = True)