from http.server import HTTPServer, BaseHTTPRequestHandler

html = """
<!DOCTYPE html>
<html>
<head>
<title>Kamboz Earn</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {
    margin: 0;
    font-family: Arial;
    background: #f1f5f9;
}
header {
    background: #102c54;
    color: white;
    padding: 22px;
    font-size: 25px;
    font-weight: bold;
}
.container { padding: 18px; }
.wallet {
    background: linear-gradient(120deg,#1456a0,#16a6bb);
    color: white;
    padding: 25px;
    border-radius: 15px;
}
.wallet h1 { font-size: 34px; }
.card {
    background: white;
    padding: 18px;
    margin-top: 15px;
    border-radius: 12px;
}
button {
    background: #1456a0;
    color: white;
    padding: 12px;
    border: none;
    border-radius: 8px;
    width: 100%;
    margin-top: 10px;
}
</style>
</head>
<body>
<header>KAMBOZ EARN</header>
<div class="container">

<div class="wallet">
<h3>My Wallet</h3>
<h1>₹0.00</h1>
<p>Available Balance</p>
</div>

<div class="card">
<h3>My Products</h3>
<p>Browse products and make genuine sales.</p>
<button onclick="alert('Product section coming soon!')">
View Products
</button>
</div>

<div class="card">
<h3>My Commission</h3>
<p>₹0.00 Earned</p>
<button onclick="alert('Commission history coming soon!')">
View Commission
</button>
</div>

<div class="card">
<h3>Withdrawal</h3>
<p>Request withdrawal of eligible earnings.</p>
<button onclick="alert('Withdrawal feature coming soon!')">
Withdraw
</button>
</div>

</div>
</body>
</html>
"""

class App(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

server = HTTPServer(("0.0.0.0", 8080), App)
print("Kamboz 

0

