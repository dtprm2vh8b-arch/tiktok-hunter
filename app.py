from flask import Flask, jsonify, render_template_string
import random
import string

app = Flask(__name__)

PAGE = """
<h2>TikTok Username Hunter</h2>
<button onclick="generate()">توليد وفحص</button>
<div id="results"></div>
<script>
async function generate() {
  const box = document.getElementById('results');
  box.innerText = 'جاري التوليد...';
  const response = await fetch('/generate');
  const data = await response.json();
  box.innerHTML = data.names.map(n =>
    '<p>@' + n + ' — غير مفحوص</p>'
  ).join('');
}
</script>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/generate")
def generate():
    chars = string.ascii_lowercase + string.digits
    names = set()
    while len(names) < 20:
        names.add(''.join(random.choices(chars, k=4)))
    return jsonify(names=sorted(names))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
