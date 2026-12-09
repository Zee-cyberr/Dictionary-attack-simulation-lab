# ZAYD BOUALI

# Flask pour creer le serveur web ainsi que les fonctions utilitaires ,redirect pour rediriger l'utilisateur request pour acceder aux données envoyées  et url_for pour générer  les URLs 
from flask import Flask, redirect, request, url_for

app = Flask(__name__)

#definit le mot de passe
LAB_PASSWORD = "frosted-window-427"


@app.get("/")
def index():
    #rediri l utilisateur
    return redirect(url_for("lab_login_page"))


@app.get("/login")
def lab_login_page():
    #code HTML
    return f"""
        <form method="post" action="{url_for("lab_login")}">
            <label for="password">Password</label>
            <input id="password" name="password" type="password" required>
            <button type="submit">Log in</button>
        </form>
    """


@app.post("/login")
def lab_login():
    #abort pour envoyer une erreur
    from flask import abort
    #extrait la valeur saisie
    password = request.form.get("password")
    #verifie le mdp
    if password == LAB_PASSWORD:
        return "Password accepted"
    else:
        abort(401)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5057)