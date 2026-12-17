import os

API_KEY = os.getenv("API_KEY")

def f(cart):
    total = 0
    for item in cart:
        if "price" not in item or "qty" not in item:
            raise ValueError("ข้อมูลสินค้าไม่ครบ")
        if item["price"] < 0 or item["qty"] < 0:
            raise ValueError("ราคาและจำนวนต้องไม่ติดลบ")
        total += item["price"] * item["qty"]
    return total
  
def average_price(cart):
    total_qty = sum(item["qty"] for item in cart)
    if total_qty == 0:
        return 0
    return f(cart) / total_qty
  
cart = [{"price": 10, "qty": 2}]

print(f(cart))
print(average_price(cart))