"""Mock Store Orders REST API for the NiFi InvokeHTTP lab. Python 3 standard library only, localhost only.

Run:   python3 store_api.py          (listens on http://127.0.0.1:8766)
GET  /health          -> 200 {"status": "ok"}
GET  /orders          -> 200 JSON array with the next 3 orders. Every 3rd call answers 503 "busy" on purpose (retry path).
GET  /orders/<id>     -> 200 one order for ids 3001-3010, 404 {"error": "order <id> not found"} for any other id.
POST /orders          -> JSON body {"order_id": .., "store": .., "product": .., "qty": .., "price": ..}
                         201 {"status": "created", ...} when qty > 0, 400 {"error": "qty must be greater than 0"} otherwise,
                         400 when the body is not JSON. The X-Store header (if sent) is echoed back as "store_header".
GET  /busy            -> always 503 (retries-exceeded try-it).
GET  /slow?delay=5    -> waits <delay> seconds, then 200 (timeout try-it).
"""
import json, sys, time
from urllib.parse import urlparse, parse_qs
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
STORES = ["Downtown", "Harbor", "Mall"]
PRODUCTS = [("Coffee Beans", 12.50), ("Green Tea", 6.75), ("Cold Brew", 4.10), ("French Press", 34.00)]
state = {"calls": 0, "page": 0}

def order(n):
    product, price = PRODUCTS[n % len(PRODUCTS)]
    return {"order_id": 3001 + n, "store": STORES[n % len(STORES)], "product": product, "qty": 1 + n % 3, "price": price}

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = json.dumps(body, indent=1).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        parts = [p for p in url.path.split("/") if p]
        if parts == ["health"]:
            return self._send(200, {"status": "ok"})
        if parts == ["busy"]:
            return self._send(503, {"error": "busy, try again"})
        if parts == ["slow"]:
            time.sleep(float(parse_qs(url.query).get("delay", ["5"])[0]))
            return self._send(200, {"status": "slow but ok"})
        if parts == ["orders"]:
            state["calls"] += 1
            if state["calls"] % 3 == 0:
                return self._send(503, {"error": "busy, try again"})
            page = state["page"]; state["page"] += 1
            return self._send(200, [order((page * 3 + i) % 10) for i in range(3)])
        if len(parts) == 2 and parts[0] == "orders":
            oid = parts[1]
            if oid.isdigit() and 3001 <= int(oid) <= 3010:
                return self._send(200, order(int(oid) - 3001))
            return self._send(404, {"error": f"order {oid} not found"})
        return self._send(404, {"error": "not found"})

    def do_POST(self):
        if urlparse(self.path).path.rstrip("/") != "/orders":
            return self._send(404, {"error": "not found"})
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        try:
            o = json.loads(body)
        except ValueError:
            return self._send(400, {"error": "body must be JSON"})
        if not isinstance(o, dict) or not isinstance(o.get("qty"), (int, float)) or o["qty"] <= 0:
            return self._send(400, {"error": "qty must be greater than 0"})
        reply = {"status": "created", "order_id": o.get("order_id"), "qty": o["qty"]}
        if self.headers.get("X-Store"):
            reply["store_header"] = self.headers["X-Store"]
        return self._send(201, reply)

    def log_message(self, fmt, *args):
        sys.stderr.write("%s %s\n" % (self.log_date_time_string(), fmt % args))

if __name__ == "__main__":
    print(f"store API on http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
