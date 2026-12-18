from pathlib import Path

from flask import Flask, abort, render_template, request


app = Flask(__name__, instance_relative_config=True)

HOUSE_SIZES = {1, 2, 3}
LIGHT_OPTIONS = {2, 3, 7, 10}
DEVICE_OPTIONS = {3, 6, 10}


def result_calculate(size, lights, device):
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5

    return round(
        size * home_coef + lights * light_coef + device * devices_coef,
        2
    )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/<int:size>")
def lights(size):
    if size not in HOUSE_SIZES:
        abort(404)

    return render_template("lights.html", size=size)


@app.route("/<int:size>/<int:lights>")
def electronics(size, lights):
    if size not in HOUSE_SIZES or lights not in LIGHT_OPTIONS:
        abort(404)

    return render_template(
        "electronics.html",
        size=size,
        lights=lights
    )


@app.route("/<int:size>/<int:lights>/<int:device>")
def end(size, lights, device):
    if (
        size not in HOUSE_SIZES
        or lights not in LIGHT_OPTIONS
        or device not in DEVICE_OPTIONS
    ):
        abort(404)

    result = result_calculate(size, lights, device)
    return render_template("end.html", result=result)


@app.route("/form")
def form():
    return render_template("form.html")


@app.route("/submit", methods=["POST"])
def submit_form():
    name = " ".join(request.form.get("name", "").split())
    email = " ".join(request.form.get("email", "").split())
    address = " ".join(request.form.get("address", "").split())
    date = request.form.get("date", "").strip()

    if not all((name, email, address, date)):
        abort(400)

    if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
        abort(400)

    # Personal information stays outside the tracked project files.
    instance_dir = Path(app.instance_path)
    instance_dir.mkdir(parents=True, exist_ok=True)

    with (instance_dir / "form.txt").open("a", encoding="utf-8") as file:
        file.write(f"Nome: {name}\n")
        file.write(f"Email: {email}\n")
        file.write(f"Endereço: {address}\n")
        file.write(f"Data: {date}\n")
        file.write("---\n")

    return render_template(
        "form_result.html",
        name=name,
        email=email,
        address=address,
        date=date
    )


if __name__ == "__main__":
    app.run(debug=False)
