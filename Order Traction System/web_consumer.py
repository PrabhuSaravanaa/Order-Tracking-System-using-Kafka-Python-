import json
from flask import Flask, Response, render_template_string
from confluent_kafka import Consumer

app = Flask(__name__)

consumer_config = {
    "bootstrap.servers": "localhost:9092",
    "group.id": "order-tracker-web",
    "auto.offset.reset": "earliest"
}
consumer = Consumer(consumer_config)
consumer.subscribe(["orders"])

# HTML template with live updates
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Order Tracking System</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
            margin: 0;
            padding: 20px;
        }
        h1 {
            text-align: center;
            color: #333;
        }
        #orders {
            margin-top: 20px;
            padding: 20px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        }
        .order {
            padding: 10px;
            border-bottom: 1px solid #ddd;
        }
    </style>
</head>
<body>
    <h1>📦 Order Tracking System</h1>
    <div id="orders">Waiting for orders...</div>

    <script>
        const eventSource = new EventSource("/stream");
        eventSource.onmessage = function(event) {
            const data = JSON.parse(event.data);
            const ordersDiv = document.getElementById("orders");
            const orderHtml = `<div class="order">🛒 ${data.quantity} x ${data.item} from ${data.user}</div>`;
            ordersDiv.innerHTML = orderHtml + ordersDiv.innerHTML;
        };
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

@app.route("/stream")
def stream():
    def event_stream():
        while True:
            msg = consumer.poll(1.0)
            if msg is None or msg.error():
                continue
            order = json.loads(msg.value().decode("utf-8"))
            yield f"data: {json.dumps(order)}\n\n"
    return Response(event_stream(), mimetype="text/event-stream")

if __name__ == "__main__":
    app.run(port=5001, threaded=True)
