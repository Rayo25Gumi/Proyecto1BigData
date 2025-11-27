from flask import Flask, request, render_template
from world import buildCountryList, getCountryData, getrangeData

app = Flask(__name__)

countryData = buildCountryList()


@app.route("/", methods=["GET", "POST"])
def index():
    paises = [pais["Country"] for pais in countryData]
    result = None
    error = None
    # print(request.form)

    if request.method == "POST":
        country_name = request.form.get("pais")
        data = getCountryData(country_name)

        if data:
            result = data    
        else:
            error = "Pais no encontrado"

    return render_template("index.html", paises=paises, result=result, error=error)


@app.route("/pagina.html", methods=["GET", "POST"])
def pagina():
    result = None
    error = None
    if request.method == "POST":
        opcion = (request.form.get("variable"))
        min = request.form.get("min")
        max = request.form.get("max")
        if ((float(min) or float(max)) < 0):
            error = "Los números no pueden ser negativos"
        elif (min > max):
            error = "El minimo no puede ser mayor al máximo"
        else:
            print(request.form)
            result = getrangeData(min, max, opcion)
    return render_template("pagina.html", result=result, error=error)


app.run(debug=True)