from flask import Flask, request
from kafka_producers import send_order

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def order_form():
    if request.method == "POST":
        user = request.form["user"]
        item = request.form["item"]
        quantity = int(request.form["quantity"])
        send_order(user, item, quantity)
        return '''
            <html>
            <head>
                <title>Order Tracking System</title>
                <style>
                    body {
                        font-family: Arial, sans-serif;
                        background: linear-gradient(135deg, #74ebd5 0%, #ACB6E5 100%);
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        height: 100vh;
                        margin: 0;
                    }
                    .container {
                        background: white;
                        padding: 30px;
                        border-radius: 12px;
                        box-shadow: 0 4px 10px rgba(0,0,0,0.2);
                        text-align: center;
                        width: 400px;
                        animation: fadeIn 1s ease-in-out;
                    }
                    h1 {
                        color: #333;
                        margin-bottom: 20px;
                    }
                    p {
                        font-size: 16px;
                        color: #555;
                    }
                    a {
                        display: inline-block;
                        margin-top: 15px;
                        text-decoration: none;
                        color: #4CAF50;
                        font-weight: bold;
                    }
                    a:hover {
                        color: #2e7d32;
                    }
                    @keyframes fadeIn {
                        from { opacity: 0; transform: translateY(-20px); }
                        to { opacity: 1; transform: translateY(0); }
                    }
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>✅ Order Tracking System</h1>
                    <p>Your order has been submitted successfully!</p>
                    <a href="/">Submit another order</a>
                </div>
            </body>
            </html>
        '''
    return '''
        <html>
        <head>
            <title>Order Tracking System</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background: linear-gradient(135deg, #74ebd5 0%, #ACB6E5 100%);
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }
                .container {
                    background: white;
                    padding: 30px;
                    border-radius: 12px;
                    box-shadow: 0 4px 10px rgba(0,0,0,0.2);
                    text-align: center;
                    width: 400px;
                    animation: fadeIn 1s ease-in-out;
                }
                h1 {
                    color: #333;
                    margin-bottom: 20px;
                }
                input {
                    width: 90%;
                    padding: 10px;
                    margin: 10px 0;
                    border: 1px solid #ccc;
                    border-radius: 6px;
                    font-size: 14px;
                }
                button {
                    background: #4CAF50;
                    color: white;
                    padding: 10px 20px;
                    border: none;
                    border-radius: 6px;
                    cursor: pointer;
                    font-size: 16px;
                    transition: background 0.3s ease;
                }
                button:hover {
                    background: #45a049;
                }
                @keyframes fadeIn {
                    from { opacity: 0; transform: translateY(-20px); }
                    to { opacity: 1; transform: translateY(0); }
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🛒 Order Tracking System</h1>
                <form method="post">
                    <input name="user" placeholder="Enter your name" required><br>
                    <input name="item" placeholder="Enter item name" required><br>
                    <input name="quantity" type="number" placeholder="Quantity" required><br>
                    <button type="submit">Submit Order</button>
                </form>
            </div>
        </body>
        </html>
    '''


if __name__ == "__main__":
    app.run(port=5000)
