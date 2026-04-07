from flask import Flask, request, send_file, render_template_string
import yt_dlp
import os

if not os.path.exists("descarga_inst"):
    os.makedirs("descarga_inst")

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Descargador Instagram</title>
</head>
<body style="font-family: Arial; text-align:center; padding:40px;">
    <h1>Descargar Video de Instagram 📸</h1>
    <form method="POST">
        <input type="text" name="url" placeholder="Pega el link aquí" size="50" required>
        <br><br>
        <button type="submit">Descargar</button>
    </form>
    <p>{{mensaje}}</p>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form["url"]

        try:
            ydl_opts = {
                'outtmpl': '%(title)s_%(id)s.%(ext)s',
    'format': 'mp4',
    'quiet': True

            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)

            filename = os.path.basename(filename)

            response = send_file(filename, as_attachment=True)

            # eliminar después de enviar
            try:
                os.remove(filename)
            except:
                pass

            return response

        except Exception as e:
            return render_template_string(HTML, mensaje="Error al descargar 😢")

    return render_template_string(HTML, mensaje="")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)