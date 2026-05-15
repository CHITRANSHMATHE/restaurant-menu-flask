from flask import Flask, render_template
import qrcode

app = Flask(__name__)

# Generate QR Code
url = "http://172.20.10.2:5000"

qr = qrcode.make(url)
qr.save("menu_qr.png")

@app.route('/')
def menu():
    items = [
        {
            "name": "Vada Pav",
            "price": "₹40",
            "description": "Spicy potato fritter inside a soft bun."
        },
        {
            "name": "Bhaji Pav",
            "price": "₹80",
            "description": "Butter pav served with spicy vegetable curry."
        },
        {
            "name": "Chilli Chicken",
            "price": "₹180",
            "description": "Chicken cooked in spicy Indo-Chinese sauce."
        },
        {
            "name": "Paneer Tikka",
            "price": "₹160",
            "description": "Grilled paneer cubes with Indian spices."
        },
        {
            "name": "Masala Dosa",
            "price": "₹120",
            "description": "Crispy dosa filled with potato masala."
        },
        {
            "name": "Mango Shake",
            "price": "₹90",
            "description": "Fresh mango milkshake with ice cream."
        }
    ]

    return render_template("menu.html", items=items)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)