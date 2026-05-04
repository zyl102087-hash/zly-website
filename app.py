from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# 模拟数据库
data = [
    {"name": "A", "value": 10},
    {"name": "B", "value": 20}
]

# 前端页面
HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <script src="https://cdn.jsdelivr.net/npm/echarts"></script>
</head>
<body>

<h2>数据图表</h2>
<div id="chart" style="width:600px;height:400px;"></div>

<h3>修改数据</h3>
<input id="name" placeholder="名称">
<input id="value" placeholder="数值">
<button onclick="addData()">添加</button>

<script>
function loadChart() {
    fetch('/api/data')
    .then(res => res.json())
    .then(data => {
        var chart = echarts.init(document.getElementById('chart'));

        chart.setOption({
            xAxis: {
                type: 'category',
                data: data.map(d => d.name)
            },
            yAxis: {
                type: 'value'
            },
            series: [{
                data: data.map(d => d.value),
                type: 'bar'
            }]
        });
    });
}

function addData() {
    const name = document.getElementById('name').value;
    const value = document.getElementById('value').value;

    fetch('/api/data', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({name, value: Number(value)})
    }).then(() => loadChart());
}

loadChart();
</script>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/api/data', methods=['GET'])
def get_data():
    return jsonify(data)

@app.route('/api/data', methods=['POST'])
def add_data():
    new_data = request.json
    data.append(new_data)
    return jsonify({"success": True})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
