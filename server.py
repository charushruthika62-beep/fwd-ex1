from http.server import HTTPServer, BaseHTTPRequestHandler

class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>TCP/IP Protocol Suite</title>
        </head>

        <body>
            <h1>Simple Web Server</h1>

            <h2>Student Details</h2>
            <p><b>Name:</b> charu shruthika</p>
            <p><b>Register Number:</b> 26019604</p>

            <h2>TCP/IP Protocol Suite</h2>

            <ul>
                <li>Application Layer</li>
                <ul>
                    <li>HTTP</li>
                    <li>HTTPS</li>
                    <li>FTP</li>
                    <li>SMTP</li>
                    <li>DNS</li>
                    <li>SSH</li>
                    <li>Telnet</li>
                </ul>

                <li>Transport Layer</li>
                <ul>
                    <li>TCP</li>
                    <li>UDP</li>
                </ul>

                <li>Internet Layer</li>
                <ul>
                    <li>IP</li>
                    <li>ICMP</li>
                    <li>ARP</li>
                </ul>

                <li>Network Access Layer</li>
                <ul>
                    <li>Ethernet</li>
                    <li>Wi-Fi</li>
                </ul>
            </ul>

        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(html.encode())


server = HTTPServer(("127.0.0.1", 8000), MyServer)

print("Server started at http://127.0.0.1:8000")

server.serve_forever()