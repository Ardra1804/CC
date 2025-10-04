from flask import Flask, render_template_string, request

app = Flask(__name__)

# -------------------------------
# HTML Template with Modern UI
# -------------------------------
template = """
<!DOCTYPE html>
<html>
<head>
    <title>Cloud Storage Pricing Calculator</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap" rel="stylesheet">
    <style>
        body {
            font-family: 'Roboto', sans-serif;
            margin: 0;
            padding: 0;
            background: linear-gradient(135deg, #74ABE2, #5563DE);
            color: #333;
        }
        .container {
            max-width: 900px;
            margin: 50px auto;
            background: #fff;
            padding: 40px;
            border-radius: 16px;
            box-shadow: 0 12px 24px rgba(0,0,0,0.2);
        }
        h1 {
            text-align: center;
            margin-bottom: 30px;
            color: #222;
        }
        form {
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
            justify-content: space-between;
        }
        input, select, button {
            padding: 12px;
            border-radius: 8px;
            border: 1px solid #ccc;
            font-size: 16px;
        }
        input, select { flex: 1 1 45%; }
        button {
            flex: 1 1 100%;
            background: linear-gradient(90deg, #FF7E5F, #FD3A69);
            color: white;
            font-weight: bold;
            border: none;
            cursor: pointer;
            transition: 0.3s;
        }
        button:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 16px rgba(0,0,0,0.3);
        }
        .result {
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
            margin-top: 30px;
            justify-content: center;
        }
        .card {
            background: linear-gradient(135deg, #ffffff, #f0f0f0);
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 8px 16px rgba(0,0,0,0.2);
            flex: 1 1 250px;
            text-align: center;
            transition: 0.3s;
        }
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 24px rgba(0,0,0,0.3);
        }
        .card h2 { margin-bottom: 15px; color: #444; }
        .card p { font-size: 18px; margin: 8px 0; }
        table { width: 100%; border-collapse: collapse; margin-top: 15px; }
        th, td { border: 1px solid #aaa; padding: 12px; text-align: center; }
        th { background: #5563DE; color: #fff; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Cloud Storage Pricing Calculator</h1>
        <form method="post">
            <input type="number" name="storage_gb" min="1" placeholder="Enter Storage in GB" required value="{{storage}}">
            <select name="cloud_choice">
                <option value="Azure" {% if cloud=='Azure' %}selected{% endif %}>Azure</option>
                <option value="GCP" {% if cloud=='GCP' %}selected{% endif %}>GCP</option>
                <option value="AWS" {% if cloud=='AWS' %}selected{% endif %}>AWS</option>
                <option value="Compare" {% if cloud=='Compare' %}selected{% endif %}>Compare All</option>
            </select>
            <button type="submit">Calculate</button>
        </form>
        
        {% if result %}
        <div class="result">
            {{ result|safe }}
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

# -------------------------------
# Built-in Storage Pricing (USD per GB per Month)
# -------------------------------
storage_prices = {
    "Azure": 0.02,
    "GCP": 0.018,
    "AWS": 0.023
}

# -------------------------------
# Helper Functions
# -------------------------------
def render_storage_cards(storage_gb, cloud_choice):
    cards = ""
    if cloud_choice in ["Azure", "GCP", "AWS"]:
        total = storage_gb * storage_prices[cloud_choice]
        cards += f"""
        <div class="card">
            <h2>{cloud_choice}</h2>
            <p>Price per GB: ${storage_prices[cloud_choice]:.3f}</p>
            <p>Storage: {storage_gb} GB</p>
            <p><strong>Estimated Monthly Cost: ${total:.2f}</strong></p>
        </div>
        """
    elif cloud_choice == "Compare":
        for cloud, price in storage_prices.items():
            total = storage_gb * price
            cards += f"""
            <div class="card">
                <h2>{cloud}</h2>
                <p>Price per GB: ${price:.3f}</p>
                <p>Storage: {storage_gb} GB</p>
                <p><strong>Estimated Monthly Cost: ${total:.2f}</strong></p>
            </div>
            """
    else:
        cards = "<p>Invalid selection</p>"
    return cards

# -------------------------------
# Flask Route
# -------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    storage = ""
    cloud = "Azure"
    if request.method == "POST":
        try:
            storage = float(request.form["storage_gb"])
        except:
            storage = 0
        cloud = request.form["cloud_choice"]
        result = render_storage_cards(storage, cloud)
    return render_template_string(template, result=result, storage=storage, cloud=cloud)

# -------------------------------
# Run App
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)

