from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/hasil', methods=['POST'])
def hasil():
    # Endpoint untuk menampilkan halaman hasil
    try:
        waktu_kedatangan = float(request.form.get('kedatangan', 0))
        waktu_pelayanan = float(request.form.get('pelayanan', 0))

        if waktu_kedatangan <= 0 or waktu_pelayanan <= 0:
            return render_template('index.html', error="Input harus lebih dari 0"), 400

        # Perhitungan parameter antrian M/M/2
        lamda = 1.0 / waktu_kedatangan  # Laju kedatangan (λ)
        mu = 1.0 / waktu_pelayanan      # Laju pelayanan (μ)
        c = 2                            # Jumlah pelayan

        # Pemanfaatan pelayan: ρ = λ / (c*μ) = λ / (2μ)
        rho = lamda / (c * mu)

        if rho >= 1:
            return render_template('index.html', error="Sistem tidak stabil: ρ >= 1. Kurangi waktu kedatangan atau tingkatkan waktu pelayanan"), 400

        # Rumus M/M/2 sederhana (dari gambar)
        # W = 1 / (μ - λ/2)
        # Wq = λ² / (2μ(μ - λ/2))
        
        denominator = mu - (lamda / c)
        if denominator <= 0:
            return render_template('index.html', error="Perhitungan tidak valid: sistem tidak stabil"), 400

        W = 1.0 / denominator
        Wq = (lamda ** 2) / (c * mu * denominator)

        # Langkah perhitungan detail dengan format matematika LaTeX
        steps = []
        steps.append(f"<strong>Langkah 1: Perhitungan Laju Kedatangan dan Pelayanan</strong>")
        steps.append(f"$$\\lambda = \\frac{{1}}{{\\text{{waktu antar kedatangan}}}} = \\frac{{1}}{{{waktu_kedatangan}}} = {round(lamda, 4)} \\text{{ pelanggan/menit}}$$")
        steps.append(f"$$\\mu = \\frac{{1}}{{\\text{{waktu pelayanan}}}} = \\frac{{1}}{{{waktu_pelayanan}}} = {round(mu, 4)} \\text{{ pelanggan/menit}}$$")
        
        steps.append(f"")
        steps.append(f"<strong>Langkah 2: Perhitungan Pemanfaatan Pelayan</strong>")
        steps.append(f"$$\\rho = \\frac{{\\lambda}}{{2\\mu}} = \\frac{{{round(lamda, 4)}}}{{2 \\times {round(mu, 4)}}} = {round(rho, 4)}$$")
        
        steps.append(f"")
        steps.append(f"<strong>Langkah 3: Perhitungan Waktu Rata-rata dalam Sistem</strong>")
        steps.append(f"$$W = \\frac{{1}}{{\\mu - \\frac{{\\lambda}}{{2}}}} = \\frac{{1}}{{{round(mu, 4)} - {round(lamda/c, 4)}}} = \\frac{{1}}{{{round(denominator, 4)}}} = {round(W, 4)} \\text{{ menit}}$$")
        
        steps.append(f"")
        steps.append(f"<strong>Langkah 4: Perhitungan Waktu Rata-rata dalam Antrian</strong>")
        steps.append(f"$$W_q = \\frac{{\\lambda^2}}{{2\\mu(\\mu - \\frac{{\\lambda}}{{2}})}}$$")
        steps.append(f"$$W_q = \\frac{{{round(lamda, 4)}^2}}{{2 \\times {round(mu, 4)} \\times {round(denominator, 4)}}}$$")
        steps.append(f"$$W_q = \\frac{{{round(lamda**2, 6)}}}{{{round(c * mu * denominator, 6)}}} = {round(Wq, 4)} \\text{{ menit}}$$")
        


        return render_template(
            'hasil.html',
            lamda=round(lamda, 4),
            mu=round(mu, 4),
            rho=round(rho, 4),
            W=round(W, 4),
            Wq=round(Wq, 4),
            steps=steps,
            waktu_kedatangan=waktu_kedatangan,
            waktu_pelayanan=waktu_pelayanan
        )

    except ValueError:
        return render_template('index.html', error="Input harus berupa angka yang valid"), 400
    except Exception as e:
        return render_template('index.html', error=f"Terjadi kesalahan: {str(e)}"), 400


@app.route('/api/hasil', methods=['POST'])
def api_hasil():
    # Endpoint untuk kompatibilitas AJAX (tidak digunakan)
    pass


if __name__ == '__main__':
    app.run(debug=True)
