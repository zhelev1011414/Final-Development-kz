from flask import Flask, render_template, request, jsonify
app = Flask(__name__)

app.config['SECRET_KEY'] = 'devkey'
ACCOUNTS_FILE = "accounts.txt"
MESSAGES_FILE = "messages.txt"


def user_exists(username, password=None):
    try:
        with open(ACCOUNTS_FILE, "r") as f:
            for line in f:
                u, p = line.strip().split(",")
                if password:
                    if u == username and p == password:
                        return True
                else:
                    if u == username:
                        return True
    except FileNotFoundError:
        pass
    return False


@app.route("/")
def login_page():
    return render_template("index.html")


@app.route("/chat")
def chat_page():
    return render_template("chat.html")


@app.route("/create-account", methods=["POST"])
def create_account():
    data = request.json
    username = data["username"]
    password = data["password"]

    if user_exists(username):
        return jsonify({"success": False, "message": "Username already exists"})

    with open(ACCOUNTS_FILE, "a") as f:
        f.write(f"{username},{password}\n")

    return jsonify({"success": True})


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data["username"]
    password = data["password"]

    if user_exists(username, password):
        return jsonify({"success": True})
    else:
        return jsonify({"success": False, "message": "Invalid login"})


@app.route("/send-message", methods=["POST"])
def send_message():
    data = request.json
    message = data["message"]

    with open(MESSAGES_FILE, "a") as f:
        f.write(message + "\n")

    return jsonify({"success": True})


@app.route("/messages")
def get_messages():
    try:
        with open(MESSAGES_FILE, "r") as f:
            messages = [line.strip() for line in f]
    except FileNotFoundError:
        messages = []

    return jsonify(messages)


if __name__ == "__main__":
    app.run(debug=True)
