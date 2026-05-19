import json
from pathlib import Path

scores = json.loads(
    Path("outputs/scores/scores.json").read_text()
)

html = """
<html>
<head><title>Compiler Benchmark</title></head>
<body>
<h1>Compiler Diagnostic Benchmark</h1>
<table border="1">
<tr>
<th>Compiler</th>
<th>File</th>
<th>Diagnosis</th>
<th>Location</th>
<th>Fix-it</th>
<th>Clarity</th>
<th>Total</th>
</tr>
"""

for s in scores:
    html += f"""
    <tr>
        <td>{s['compiler']}</td>
        <td>{s['file']}</td>
        <td>{s['diagnosis']}</td>
        <td>{s['location']}</td>
        <td>{s['fixit']}</td>
        <td>{s['clarity']}</td>
        <td>{s['total']}</td>
    </tr>
    """

html += "</table></body></html>"

Path("outputs/report.html").write_text(html)

print("Detailed report generated")
