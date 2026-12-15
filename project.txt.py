import http.server
import socketserver
import json

active_sessions = {}

class CollaborativeEngineHandle(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-length'])
        post_data = self.rfile.read(content_length)

        received_payload = json.loads(post_data.decode('utf-8'))
        room_id = received_payload.get("room_id")
        typed_code = received_payload.get("code_text")
        active_sessions[room_id] = typed_code
        with open("autosave.txt","w",encoding="utf-8") as f:
            f.write(typed_code)
        print(f"---Live Data Recieved:{typed_code}---")
        self.send_response(200)


        self.send_header("Content-Type","application/json")
        self.end_headers()
        response_message = {"status": "success","message": "Code synced successfully"}
        self.wfile.write(json.dumps(response_message).encode('utf-8'))
    def do_GET(self):
        if self.path.startswith("/get_code"):
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.end_headers()
            self.wfile.write(json.dumps(active_sessions).encode('utf-8'))
        else:
            super().do_GET()
    def log_message(self, format, *args):
        return 
PORT = 8000
with socketserver.TCPServer(("",PORT),CollaborativeEngineHandle) as httpd:
    print(f"CS Engineering Server initialized.")
    print(f"Running completely offline at http://192.168.43.196:{PORT}")
    httpd.serve_forever() 
        


