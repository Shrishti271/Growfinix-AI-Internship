from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def extract_data(text):
    data = {
        "customer_name": "",
        "source": "",
        "destination": "",
        "departure_date": "",
        "return_date": ""
    }

    # Customer Name
    name = re.search(r"(?:my name is|i am)\s+([A-Za-z ]+)", text, re.IGNORECASE)
    if name:
        data["customer_name"] = name.group(1).strip()

    # Source and Destination
    trip = re.search(r"from\s+([A-Za-z ]+)\s+to\s+([A-Za-z ]+)", text, re.IGNORECASE)
    if trip:
        data["source"] = trip.group(1).strip()
        data["destination"] = trip.group(2).strip()

    # Departure Date
    depart = re.search(
        r"(?:departure|depart|on)\s*(?:date)?\s*(?:is)?\s*([0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4})",
        text,
        re.IGNORECASE
    )
    if depart:
        data["departure_date"] = depart.group(1)

    # Return Date
    ret = re.search(
        r"(?:return|returning)\s*(?:on)?\s*([0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4})",
        text,
        re.IGNORECASE
    )
    if ret:
        data["return_date"] = ret.group(1)

    return data


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/extract", methods=["POST"])
def extract():
    text = request.json["text"]
    result = extract_data(text)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)