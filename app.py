from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    tasks = []  # in-memory store, fine for a sample

    @app.get("/")
    def home():
        return jsonify(message="Hello from Flask!")

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/tasks")
    def list_tasks():
        return jsonify(tasks)

    @app.post("/tasks")
    def add_task():
        data = request.get_json(silent=True) or {}
        title = data.get("title", "").strip()
        if not title:
            return jsonify(error="title is required"), 400
        task = {"id": len(tasks) + 1, "title": title}
        tasks.append(task)
        return jsonify(task), 201

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
