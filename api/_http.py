"""Translate the demo's response dictionaries to Vercel HTTP responses."""


def write_response(request, result):
    request.send_response(result["statusCode"])
    for name, value in result["headers"].items():
        request.send_header(name, value)
    request.end_headers()
    if result["body"]:
        request.wfile.write(result["body"].encode("utf-8"))


def preflight(request):
    request.send_response(204)
    request.send_header("Access-Control-Allow-Origin", "*")
    request.send_header("Access-Control-Allow-Methods", request.allowed_methods)
    request.send_header("Access-Control-Allow-Headers", "Content-Type")
    request.end_headers()
