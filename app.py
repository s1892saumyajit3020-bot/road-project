from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>Smart Road Issue Detection</title>
        <style>
            body{
                font-family:Arial;
                background:#f4f4f4;
                text-align:center;
                padding:50px;
            }
            .box{
                background:white;
                padding:30px;
                border-radius:15px;
                width:60%;
                margin:auto;
                box-shadow:0px 0px 10px gray;
            }
            h1{color:#2563eb;}
            button{
                padding:10px 20px;
                background:#2563eb;
                color:white;
                border:none;
                border-radius:10px;
                font-size:18px;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h1>🚧 Smart Road Issue Detection</h1>
            <p>Report potholes, broken roads, waterlogging issues.</p>
            <button>Professional Project Running Successfully</button>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)