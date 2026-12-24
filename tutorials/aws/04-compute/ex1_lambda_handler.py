"""Session 4: a Lambda function behind API Gateway, run on your laptop.

Lambda calls handler(event, context). API Gateway turns an HTTP request into the
event dict below, and turns the returned dict back into an HTTP response.
"""
import json

PRICES = {"paneer-tikka": 180, "dal-makhani": 150, "veg-biryani": 200}


def handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")
        dish, qty = body["dish"], int(body.get("quantity", 1))
    except (ValueError, KeyError):
        return {"statusCode": 400, "body": json.dumps({"error": "send dish and quantity"})}
    if dish not in PRICES:
        return {"statusCode": 404, "body": json.dumps({"error": f"{dish} is not on the menu"})}
    return {"statusCode": 200, "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"dish": dish, "quantity": qty, "totalRupees": PRICES[dish] * qty})}


def api_gateway_event(method, path, body):
    """A cut-down API Gateway (HTTP API, payload 2.0) event."""
    return {"version": "2.0", "routeKey": f"{method} {path}", "rawPath": path,
            "requestContext": {"http": {"method": method, "path": path}}, "body": json.dumps(body)}


if __name__ == "__main__":
    for body in [{"dish": "paneer-tikka", "quantity": 2}, {"dish": "pizza"}, {}]:
        response = handler(api_gateway_event("POST", "/orders", body), context=None)
        print(f"POST /orders {json.dumps(body):38} -> {response['statusCode']} {response['body']}")
