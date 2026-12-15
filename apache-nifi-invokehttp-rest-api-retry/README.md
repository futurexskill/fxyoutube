# Apache NiFi InvokeHTTP: call a REST API and retry when it's busy

Files and steps for the FutureX Skills video. Tested on Apache NiFi 2.13.0. Free to use.

The video builds lane 1 (GET /orders with retries). Lanes 2 and 3 below (a URL built with Expression Language, and a POST with a JSON body) use the same practice API, if you want to keep going. Start the API with `python3 store_api.py`: no account and no key needed.


Tested on NiFi 2.13.0 on 2026-12-13. Running example: the store-orders shop calls its own Orders API.
Everything runs on your machine. The API in this folder is a small Python 3 script (standard library only) on
`127.0.0.1:8766`, so no cloud account and no API key are needed.

## What you build
| Lane | Processors | Shows |
|---|---|---|
| 1 | GenerateFlowFile `Trigger` → InvokeHTTP `Get Orders` (GET /orders) → RetryFlowFile `Retry Up To 3` | calling an API, the five InvokeHTTP relationships, 503 → Retry → back off → try again |
| 2 | GenerateFlowFile `Order Lookup` (attribute `order.id`) → InvokeHTTP `Get Order by ID` (GET /orders/${order.id}) | a URL built with Expression Language, 200 vs 404 (No Retry) |
| 3 | GenerateFlowFile `New Order` (JSON) → InvokeHTTP `Create Order` (POST /orders + header) | sending a JSON body and a header, 201 vs 400 (No Retry) |

## The API (store_api.py)
Start it in a terminal: `python3 store_api.py` (prints `store API on http://127.0.0.1:8766`). Stop it with Ctrl+C.
| Call | Answer |
|---|---|
| `GET /orders` | 200 + JSON array with the next 3 orders. **Every 3rd call answers 503 "busy"** on purpose |
| `GET /orders/<id>` | 200 + one order for ids 3001–3010, 404 `{"error": "order <id> not found"}` for any other id |
| `POST /orders` | JSON body. 201 `{"status": "created", ...}` when `qty` > 0, 400 `{"error": "qty must be greater than 0"}` otherwise. The `X-Store` request header is echoed back as `store_header` |
| `GET /busy` | always 503 (try-it 2) |
| `GET /slow?delay=5` | answers after 5 s (try-it 3) |
| `GET /health` | 200 `{"status": "ok"}` |
Tip: open `http://127.0.0.1:8766/orders` in the browser first to see what NiFi will receive.

## InvokeHTTP relationships (2.13.0)
| Relationship | Gets | When |
|---|---|---|
| **Response** | a NEW FlowFile with the response body as content | status 2xx |
| **Original** | the incoming (request) FlowFile | status 2xx (auto-terminate it if you don't need it) |
| **Retry** | the incoming FlowFile | status 5xx (server problem, may work later) |
| **No Retry** | the incoming FlowFile | status 1xx, 3xx, 4xx (our request is wrong, sending it again won't help) |
| **Failure** | the incoming FlowFile | no HTTP answer at all: connection refused, timeout, unknown host |
Every result FlowFile gets attributes `invokehttp.status.code`, `invokehttp.status.message`, `invokehttp.request.url`,
`invokehttp.request.duration`, `invokehttp.tx.id`. Response FlowFiles get `mime.type` from the Content-Type header.
No Retry / Retry FlowFiles carry the error body in `invokehttp.response.body`. Failure FlowFiles carry
`invokehttp.java.exception.class` and `invokehttp.java.exception.message`.

## Steps
### Lane 1: GET /orders with retry
1. New process group, enter it.
2. GenerateFlowFile → name `Trigger`, File Size `0B` (the request needs no content). Don't start it: use **Run Once**.
3. InvokeHTTP → name `Get Orders`: HTTP Method `GET`, HTTP URL `http://127.0.0.1:8766/orders`.
   Relationships tab: auto-terminate **Original**.
4. Connect Trigger success → Get Orders. Add a funnel `orders` and connect **Response** to it. Add a funnel `errors`
   and connect **No Retry** and **Failure** to it (one connection, check both).
5. RetryFlowFile → name `Retry Up To 3`: Maximum Retries `3` (default). Settings: Penalty Duration `5 sec` (how long to
   wait before trying again). Connect Get Orders **Retry** → Retry Up To 3, Retry Up To 3 **retry** → Get Orders,
   **retries_exceeded** → `errors` (`failure` is already auto-terminated). Leave Retry Up To 3 **stopped** for now.
6. Start Get Orders, Run Once on Trigger twice → `orders` queue 2. List queue → View content: a JSON array of 3 orders.
   View details → Attributes: `invokehttp.status.code = 200`, `mime.type = application/json`, `invokehttp.request.url`.
7. Run Once a third time → the API answers 503 → the FlowFile waits in the **Retry** queue (Get Orders → Retry Up To 3)
   with `invokehttp.status.code = 503`, `invokehttp.response.body = {"error": "busy, try again"}`.
8. Start Retry Up To 3: the FlowFile waits 5 s (penalty), goes back to Get Orders and succeeds (the 4th call is a 200).
   The new FlowFile in `orders` has `flowfile.retries = 1`.

Expected after lane 1: `orders` 3 FlowFiles (one with `flowfile.retries = 1`), `errors` 0.

### Lane 2: dynamic URL (GET /orders/${order.id})
9. GenerateFlowFile → name `Order Lookup`, File Size `0B`, add a property (+) `order.id` = `3001`
   (dynamic properties become FlowFile attributes).
10. InvokeHTTP → name `Get Order by ID`: URL `http://127.0.0.1:8766/orders/${order.id}`, auto-terminate Original.
    Response → funnel `found`; No Retry → funnel `not found`; Retry and Failure → `errors`.
11. Start Get Order by ID, Run Once → `found` 1: content `{"order_id": 3001, "store": "Downtown", ...}`,
    `invokehttp.request.url = http://127.0.0.1:8766/orders/3001`.
12. Change `order.id` to `9999`, Run Once → `not found` 1: `invokehttp.status.code = 404`,
    `invokehttp.response.body = {"error": "order 9999 not found"}`.

### Lane 3: POST a new order
13. GenerateFlowFile → name `New Order`, Custom Text
    `{"order_id": 4001, "store": "Downtown", "product": "Coffee Beans", "qty": 2, "price": 12.5}`, Mime Type `application/json`.
14. InvokeHTTP → name `Create Order`: HTTP Method `POST`, URL `http://127.0.0.1:8766/orders`. Request Content-Type stays
    `${mime.type}` (so the API is told it is JSON). Add a property (+) `X-Store` = `Downtown`: every dynamic property
    is sent as an HTTP header. Auto-terminate Original. Response → funnel `created`; No Retry → funnel `rejected`;
    Retry and Failure → `errors`.
15. Start Create Order, Run Once → `created` 1: `invokehttp.status.code = 201`, content
    `{"status": "created", "order_id": 4001, "qty": 2, "store_header": "Downtown"}` (the API saw our header).
16. Change Custom Text to order 4002 with `"qty": 0`, Run Once → `rejected` 1: 400, `invokehttp.response.body =
    {"error": "qty must be greater than 0"}`. The FlowFile still holds the order we sent, so it can be fixed and resent.

### Failure: no answer at all
17. Stop Get Order by ID, change the URL port to `8799` (nothing listens there), start, Run Once on Order Lookup →
    `errors` 1 with `invokehttp.java.exception.class` (a connect exception) and no status code. Put the port back to 8766.

## Try it yourself
1. **Body into an attribute.** On Get Order by ID set Response Body Attribute Name `api.response` and connect Original
   to a funnel. Run Once (order.id 3001): no Response FlowFile now; the Original FlowFile carries
   `api.response = {"order_id": 3001, ...}`. Useful to enrich a FlowFile without replacing its content.
2. **Give up after 3 tries.** Point Get Orders at `http://127.0.0.1:8766/busy` (always 503). Run Once: the FlowFile goes
   round Retry Up To 3 three times (about 35 s a round: InvokeHTTP's 30 s penalty + RetryFlowFile's 5 s), then to
   `errors` through **retries_exceeded**. Retry Up To 3 shows In 4 / Out 4. RetryFlowFile **removes** `flowfile.retries`
   when it gives up, so the FlowFile in `errors` has status 503 but no retry counter.
3. **Timeouts.** Point Get Order by ID at `http://127.0.0.1:8766/slow?delay=5` and set Socket Read Timeout `2 secs`.
   Run Once → Failure with `invokehttp.java.exception.class = java.net.SocketTimeoutException` (Read timed out).

## Notes (2.13.0, tested)
- Retry and No Retry only see the request FlowFile; only 2xx makes a Response FlowFile.
- With Response Body Attribute Name set, a 2xx answer goes to Original (body in the attribute), not to Response.
- RetryFlowFile penalizes the FlowFile before each retry (Penalize Retries = true); the wait is the processor's
  Penalty Duration (Settings, default 30 sec).
- `flowfile.retries` is RetryFlowFile's default Retry Attribute; it counts the retries.
- Funnels have no name: the `orders`, `errors`, `found` ... names in these steps are **connection names** (Create
  Connection → Settings → Name), which is what the queue listing shows.
- RetryFlowFile's **failure** relationship is auto-terminated by default in 2.13.0; only connect retries_exceeded.
- Response headers become attributes too (e.g. `Content-Type`, `Server`, `Date`).
