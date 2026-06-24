from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime
import qrcode
import io
import base64


# Création de l'application Flask
app = Flask(__name__)

def init_db():
    # Connexion à la base de données - fichier sera créé automatiquement
    conn = sqlite3.connect('tourism.db')
    c = conn.cursor()
    print("Base de données connectée") 

    # Créer table reservation pour les réservations
    c.execute('''CREATE TABLE IF NOT EXISTS reservations
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  name TEXT, 
                  email TEXT, 
                  destination TEXT, 
                  travel_date TEXT, 
                  num_tickets INTEGER, 
                  qr_code TEXT)''')

    # Créer table reviews pour les avis
    c.execute('''CREATE TABLE IF NOT EXISTS reviews
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  destination TEXT, 
                  name TEXT, 
                  rating INTEGER, 
                  comment TEXT, 
                  date TEXT)''')
    
    conn.commit() # Sauvegarder
    conn.close() # Fermer
    print("Tables créées avec succès") 

init_db() # Créer les tables au démarrage

# Dictionnaire contenant toutes les données des destinations touristiques
DEST_DATA = {
    "Marrakech": {
        "title": "Marrakech - The Red City",
        "main_img": "/static/marrakech1.jpg",
        "gallery": ["/static/marrakech2.jpeg", "/static/marrakech3.jpg", "/static/marrakech4.jpg"],
        "desc": "Marrakech is the heart of Moroccan tourism. A vibrant city famous for Jemaa el-Fnaa Square, historic palaces, and colorful souks.",
        "best_time": "March - May & September - November",
        "places": ["Jemaa el-Fnaa Square", "Bahia Palace", "Majorelle Garden"]
    },
    "Chefchaouen": {
        "title": "Chefchaouen - The Blue Pearl",
        "main_img": "/static/chefchaoune1.jpeg",
        "gallery": ["/static/chefchaoune2.png", "/static/chefchaoune3.png", "/static/chefchaoune4.png"],
        "desc": "Chefchaouen is a magical blue city in the Rif Mountains. Known for its peaceful atmosphere, blue streets, and stunning mountain views.",
        "best_time": "April - June & September - October",
        "places": ["Medina Old Town", "Ras El Ma", "Uta el Hammam Square"]
    },
    "Merzouga": {
        "title": "Merzouga - Gateway to Sahara",
        "main_img": "/static/merzouga1.png",
        "gallery": ["/static/merzouga2.png", "/static/merzouga3.png", "/static/merzouga4.png"],
        "desc": "Merzouga is the main gateway to the Sahara Desert. Famous for golden sand dunes, camel trekking, and magical desert sunsets.",
        "best_time": "October - April",
        "places": ["Erg Chebbi Dunes", "Camel Trekking", "Desert Camp"]
    },
    "Agadir": {
        "title": "Agadir - Coastal Paradise",
        "main_img": "/static/agadir1.png",
        "gallery": ["/static/agadir2.png", "/static/agadir3.png", "/static/agadir4.png"],
        "desc": "Agadir is a modern coastal city with beautiful beaches and year-round sunshine. Perfect for relaxation and water sports.",
        "best_time": "Year-round",
        "places": ["Agadir Beach", "Souk El Had", "Agadir Marina"]
    },
    "Fes": {
        "title": "Fes - Cultural Capital",
        "main_img": "/static/fes1.png",
        "gallery": ["/static/fes2.png", "/static/fes3.png", "/static/fes4.png"],
        "desc": "Fes is Morocco's cultural and spiritual capital. Home to the oldest university and a massive medieval medina full of history.",
        "best_time": "March - May & September - November",
        "places": ["Fes el-Bali Medina", "Al-Qarawiyyin University", "Chouara Tannery"]
    },
    "Essaouira": {
        "title": "Essaouira - Wind of the Atlantic",
        "main_img": "/static/essaouira1.png",
        "gallery": ["/static/essaouira2.png", "/static/essaouira3.png", "/static/essaouira4.png"],
        "desc": "Essaouira is a charming coastal city and UNESCO World Heritage site. Famous for strong winds, fishing port, and relaxing beaches.",
        "best_time": "May - July",
        "places": ["The Port", "Medina Old Town", "Essaouira Beach"]
    }
}

# Route page d'accueil - affiche toutes les destinations
@app.route('/')
def index():
    return render_template('index.html', destinations=DEST_DATA)

# API pour récupérer les 5 derniers avis d'une destination
@app.route('/get_reviews/<dest>')
def get_reviews(dest):
    conn = sqlite3.connect('tourism.db')
    c = conn.cursor()
    # SELECT : récupérer les avis de cette destination, triés par date
    c.execute("SELECT name, rating, comment, date FROM reviews WHERE destination=? ORDER BY id DESC LIMIT 5", (dest,))
    reviews = c.fetchall()
    conn.close()
    return jsonify([{"name":r[0], "rating":r[1], "comment":r[2], "date":r[3]} for r in reviews])

# API pour ajouter un nouvel avis via JavaScript
@app.route('/add_review', methods=['POST'])
def add_review():
    data = request.get_json() # Récupérer données JSON envoyées
    conn = sqlite3.connect('tourism.db')
    c = conn.cursor()
    # INSERT : ajouter l'avis dans la base avec date d'aujourd'hui
    c.execute("INSERT INTO reviews (destination, name, rating, comment, date) VALUES (?,?,?,?,?)",
              (data['destination'], data['name'], data['rating'], data['comment'], datetime.now().strftime("%Y-%m-%d")))
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})

# Route pour traiter le formulaire de réservation
@app.route('/reserve', methods=['POST'])
def reserve():
    
    # Récupérer les données du formulaire HTML
    name = request.form['name']
    email = request.form['email']
    destination = request.form['destination']
    travel_date = request.form['travel_date']
    num_tickets = request.form['num_tickets']

    # Créer le texte pour le QR code
    qr_data = f"Nom: {name}\nDestination: {destination}\nDate: {travel_date}\nBillets: {num_tickets}"

    # Générer le QR code avec qrcode
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    # Convertir l'image en base64 pour l'afficher dans HTML
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    qr_code = base64.b64encode(buffer.getvalue()).decode()

    # Sauvegarder la réservation dans la base de données
    conn = sqlite3.connect('tourism.db')
    c = conn.cursor()
    c.execute("INSERT INTO reservations (name, email, destination, travel_date, num_tickets, qr_code) VALUES (?,?,?,?,?,?)",
              (name, email, destination, travel_date, num_tickets, qr_code))
    conn.commit()
    conn.close()

    # Envoyer vers success.html avec toutes les données + QR code + date
    return render_template('success.html', qr_code=qr_code, name=name, destination=destination, travel_date=travel_date)

# interface admin avec mot de passe                                           
ADMIN_PASSWORD = "admin123"

@app.route('/admin', methods=['GET', 'POST'])
def admin():

    if request.method == 'GET':
        return '''
        <form method="POST" style="text-align:center;margin-top:150px">
            <h2>Admin Login</h2>
            <input type="password" name="password">
            <button type="submit">Login</button>
        </form>
        '''

    if request.form['password'] != ADMIN_PASSWORD:
        return "Mot de passe incorrect"

    conn = sqlite3.connect('tourism.db')
    c = conn.cursor()

    c.execute("""
    SELECT id,name,email,destination,
    travel_date,num_tickets
    FROM reservations
    ORDER BY id DESC
    """)
    reservations = c.fetchall()

    c.execute("""
    SELECT id,destination,name,
    rating,comment,date
    FROM reviews
    ORDER BY id DESC
    """)
    reviews = c.fetchall()

    conn.close()

    return render_template(
        'admin.html',
        reservations=reservations,
        reviews=reviews,
        total_reservations=len(reservations),
        total_reviews=len(reviews)
    )

if __name__ == '__main__':
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT",5000)))