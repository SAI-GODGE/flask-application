from flask import Flask, request, render_template_string

app = Flask(__name__)

HOME_PAGE = """
<!doctype html>
<html>
<head>
    <title>WAF Demo App</title>
</head>
<body style="font-family: sans-serif; max-width: 600px; margin: 60px auto;">
    <h1>WAF demo app</h1>

    <p>
        This is a tiny app for testing AWS WAF. Try the search box below,
        then try it again from behind AWS WAF once it's attached.
    </p>

    <form action="/search" method="get">
        <input
            name="q"
            placeholder="Search something..."
            style="width:70%;padding:8px;"
        >
        <button type="submit">Search</button>
    </form>

    <p style="color:#888;font-size:13px;margin-top:40px;">
        Try a normal query like <code>shoes</code>,
        then try <code>' OR 1=1--</code> or
        <code>&lt;script&gt;alert(1)&lt;/script&gt;</code>
        to see what a request looks like when WAF isn't blocking it yet.
    </p>

</body>
</html>
"""

RESULT_PAGE = """
<!doctype html>
<html>
<head>
    <title>Search results</title>
</head>
<body style="font-family: sans-serif; max-width: 600px; margin: 60px auto;">
    <h1>Search results</h1>

    <p>You searched for: <strong>{{ query }}</strong></p>

    <p><a href="/">Back</a></p>
</body>
</html>
"""

@app.route("/")
def home():
    return HOME_PAGE


@app.route("/search")
def search():
    query = request.args.get("q", "")

    # This route intentionally does nothing dangerous with the input.
    # It exists so you have a request with a query string to send
    # malicious-looking payloads at, so you can watch WAF block them
    # at the edge before they ever reach this code.

    return render_template_string(RESULT_PAGE, query=query)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
