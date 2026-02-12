#URL building Dynamically 
####Vairiable Rules and Url building
###Jinga2 template engine

"""
{%......%} for statements
"""

from flask import Flask, render_template,redirect,url_for

#Creating the flask App
app=Flask(__name__)

#Routing the home page
@app.route("/") 
def welcome():
     return render_template('index.html')


@app.route("/success/<int:score>")
def success(score):
    res=""
    if score>=50:
        res="PASS"
    else:
        res="FAIL"

    return render_template("results.html",results=res)



@app.route("/fail/<int:score>")
def fail(score):
    return f"the person has failed and the marks is {score}"
## result checker (optional)
@app.route("/success/<int:score>")
def success(score):
    res =" "
    if score<50:
       result="fail"
    else:
       result="PASS"
    return redirect(url_for(res,score=score))
### result checker submit button html page



# run the flask app
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)