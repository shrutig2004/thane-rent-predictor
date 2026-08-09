from flask import *
from pickle import load

f = open("rp.pkl", "rb")
model = load(f)
f.close()

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        bhk = float(request.form.get("bhk"))
        sqft = float(request.form.get("sqft"))
        bath = float(request.form.get("bath"))
        fur = int(request.form.get("fur"))
        
        if fur == 1:
            d = [[bhk, sqft, bath, 1, 0, 0]]
        elif fur == 2:
            d = [[bhk, sqft, bath, 0, 1, 0]]
        else:
            d = [[bhk, sqft, bath, 0, 0, 1]]

        price = model.predict(d)
        msg = "Expected Rent = " + str(round(price[0], 2)) + "K"
        return render_template("home.html", msg=msg)
    
    else:
        return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)
