import requests
from flask import Flask, request, jsonify
from HTTPLoadTest import HTTPLoadTest
from fibonacci import fibonacci_by_value_range, fibonacci_first_n

app = Flask(__name__)

@app.route("/run_load_test", methods=["POST"])
def run_load_test():
    data = request.get_json()
    print(data)
    test = HTTPLoadTest(**data)
    test.run_test()
    return jsonify({
        "total_requests": test.num_requests,
        "concurrency": test.concurrency,
        "errors": test.errors,
        "total_time": test.total_time,
        "average_latency": test.average_latency,
        "percentiles": test.percentiles,
    })

@app.route("/fibonacci", methods=["GET"])
def get_fibonacci():
    """
    Endpoint to retrieve Fibonacci numbers.
    Supports query parameters:
    - type: "range" (default) or "first_n"
    - start: minimum value for range (default 1)
    - end: maximum value for range (default 1000)
    - n: number of Fibonacci numbers to generate (default 1000)
    """
    req_type = request.args.get("type", "range")
    if req_type == "first_n":
        try:
            n = int(request.args.get("n", 1000))
        except ValueError:
            return jsonify({"error": "Invalid value for parameter 'n'"}), 400
        result = fibonacci_first_n(n)
    else:
        try:
            start = int(request.args.get("start", 1))
            end = int(request.args.get("end", 1000))
        except ValueError:
            return jsonify({"error": "Invalid value for parameter 'start' or 'end'"}), 400
        result = fibonacci_by_value_range(start, end)
    
    return jsonify({
        "type": req_type,
        "count": len(result),
        "sequence": result
    })

if __name__ == "__main__":
    app.run(debug=True)  # Set debug=False for production
