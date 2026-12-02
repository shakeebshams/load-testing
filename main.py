import requests
from flask import Flask, request, jsonify
from HTTPLoadTest import HTTPLoadTest
from fibonacci import get_fibonacci_range, get_fibonacci_by_value_range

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
    try:
        type_param = request.args.get("type", "value")
        start = int(request.args.get("start", 1))
        end = int(request.args.get("end", 1000))
        
        if type_param == "index":
            result = get_fibonacci_range(start, end)
        else:
            result = get_fibonacci_by_value_range(start, end)
            
        return jsonify({
            "type": type_param,
            "start": start,
            "end": end,
            "count": len(result),
            "result": result
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)  # Set debug=False for production
