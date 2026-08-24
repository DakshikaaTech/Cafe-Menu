from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# Menu data
menu = {
    "Hot": {"items": {"Hot Chocolate": 3, "Coffee": 2, "Tea": 2}},
    "Cold": {"items": {"Frapuccino": 4, "Milkshake": 3, "Iced Tea": 2}},
    "Sandwich": {"items": {"Cheese Sandwich": 3, "Chicken Sandwich": 4, "Veggie Sandwich": 3, "PB&J Sandwich": 5}}
}

@app.route('/', methods=['GET', 'POST'])
def order():
    total = 0
    order_list = []
    
    if request.method == 'POST':
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        order_details = []
        
        for category, data in menu.items():
            for item_name in data['items']:
                qty_str = request.form.get(item_name, "0")
                qty = int(qty_str) if qty_str.isdigit() else 0
                
                if qty > 0:
                    price = data['items'][item_name]
                    total += (price * qty)
                    order_details.append(f"{item_name} (x{qty})")
        
        # Log to Server Terminal
        if total > 0:
            print(f"\n--- ORDER RECEIVED: {timestamp} ---")
            for item in order_details:
                print(item)
            print(f"TOTAL: {total} OMR")
            
            # Save to file
            with open("orders.txt", "a") as f:
                f.write(f"{timestamp} | Items: {', '.join(order_details)} | Total: {total} OMR\n")
        
        order_list = order_details
        
    return render_template('index.html', menu=menu, total=total, order_list=order_list)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
