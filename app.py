import random
import string
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<h2>TikTok Username Generator</h2>
<button onclick="generate()">توليد يوزرات رباعية</button>
<div id="results"></div>
<script>
async function generate() {
  const r = await fetch('/generate');
  const data = await r.json();
  document.getElementById('results').innerHTML =
    data.usernames.map(u => '<p>@' + u + ' — غير مفحوص</p>').join('');
}
</script>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/generate")
def generate():
    chars = string.ascii_lowercase + string.digits + "_."
    names = set()
    while len(names) < 20:
        names.add("".join(random.choices(chars, k=4)))
    return jsonify(usernames=sorted(names))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
