from flask import Flask

# Create Flask app
app = Flask(__name__)

# Route for home page
@app.route("/")
def  welcome ():
    return " welcome mpulse career institute . This is the best choice for bright future!"

# Run the app
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True , )
