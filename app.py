from flask import Flask, render_template, request, redirect
import sqlite3
import pymysql

app = Flask(__name__)
db = pymysql.connect(
    host="streamflix-db.crwim4gek8hi.ap-south-1.rds.amazonaws.com",
    user="admin",
    password="StreamFlix123",
    database="streamflix",
    port=3306
)

cursor = db.cursor()
movies = [
    {
        "id": 1,
        "title": "The Last Horizon",
        "category": "Action",
        "year": 2026,
        "rating": "8.9",
        "description": "A futuristic mission to save humanity from a global catastrophe.",
        "poster": "https://streamflix-sonal-2026.s3.ap-south-1.amazonaws.com/hero.png"
    },
    {
        "id": 2,
        "title": "Dark Signal",
        "category": "Sci-Fi",
        "year": 2026,
        "rating": "8.7",
        "description": "Scientists receive mysterious signals from deep space.",
        "poster": "https://streamflix-sonal-2026.s3.ap-south-1.amazonaws.com/hero.png"
    },
    {
        "id": 3,
        "title": "City Chase",
        "category": "Action",
        "year": 2026,
        "rating": "8.5",
        "description": "An undercover officer uncovers a powerful crime network.",
        "poster": "https://streamflix-sonal-2026.s3.ap-south-1.amazonaws.com/hero.png"
    }
]

my_list = []
@app.route("/mylist/<int:movie_id>")
def add_to_mylist(movie_id):

    for movie in movies:
        if movie["id"] == movie_id:
            if movie not in my_list:
                my_list.append(movie)

    return redirect("/wishlist")

@app.route("/wishlist")
def wishlist():
    return render_template(
        "wishlist.html",
        movies=my_list
    )

@app.route("/")
def home():
    cursor.execute("""
        SELECT id, title, genre, rating, image
        FROM movies
    """)

    cursor.execute("""
        SELECT id, title, genre, rating, image
        FROM movies
    """)

    rows = cursor.fetchall()

    movies = []

    for row in rows:
        movies.append({
            "id": row[0],
            "title": row[1],
            "category": row[2],
            "rating": row[3],
            "poster": row[4]
        })

    return render_template("index.html", movies=movies)


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("streamflix.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (fullname, email, password) VALUES (?, ?, ?)",
            (fullname, email, password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

@app.route("/search")
def search():
    query = request.args.get("q", "").lower()

    result = []

    for movie in movies:
        if query in movie["title"].lower():
            result.append(movie)

    return render_template("search.html", movies=result, query=query)

@app.route("/movie/<int:movie_id>")
def movie_details(movie_id):

    selected_movie = None

    for movie in movies:
        if movie["id"] == movie_id:
            selected_movie = movie
            break

    return render_template(
        "movie.html",
        movie=selected_movie
    )

@app.route("/dashboard")
def dashboard():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
