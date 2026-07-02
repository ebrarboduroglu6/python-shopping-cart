class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.__stock = stock

    
    def get_stock(self):
        return self.__stock

    
    def update_stock(self, quantity):
        self.__stock += quantity

    def show_info(self):
        
        return f"{self.product_id}. {self.name} | Fiyat: {self.price} TL | Stok: {self.__stock}"


class Cart:
    def __init__(self):
        self.items = {}  

    def add_item(self, product, quantity):
        if quantity <= 0:
            return "Adet 0'dan büyük olmalıdır."

        
        if product.get_stock() < quantity:
            return "Yeterli stok yok."

        
        if product in self.items:
            self.items[product] += quantity
        else:
            self.items[product] = quantity

        
        product.update_stock(-quantity)
        return f"{product.name} sepete eklendi."

    def remove_item(self, product):
        if product in self.items:
            
            product.update_stock(self.items[product])
            del self.items[product]  
            return "Ürün sepetten çıkarıldı."
        return "Ürün sepette bulunamadı."

    def show_cart(self):
        print("\n--- SEPETİNİZ ---")
        if not self.items:
            print("Sepetiniz boş.")
            return

        total = 0
        for product, quantity in self.items.items():
            item_total = product.price * quantity
            total += item_total
            print(f"{product.name} - {quantity} adet - {item_total} TL")
        print(f"Toplam Tutar: {total} TL")

products = [
    Product(1, "Laptop", 25000, 5),
    Product(2, "Mouse", 500, 10),
    Product(3, "Klavye", 1200, 8)
]
cart = Cart()

while True:
    print("\n===== MENÜ =====")
    print("1. Ürünleri Göster\n2. Sepete Ürün Ekle\n3. Sepeti Göster\n4. Sepetten Ürün Çıkar\n5. Çıkış")
    choice = input("Seçiminiz: ")

    if choice == "1":
        print("\n--- ÜRÜN LİSTESİ ---")
        for p in products:
            print(p.show_info())

    elif choice == "2":
        try:
            p_id = int(input("Ürün ID: "))
            qty = int(input("Adet: "))

            product = next((p for p in products if p.product_id == p_id), None)

            if product:
                print(cart.add_item(product, qty))
            else:
                print("Ürün bulunamadı.")
        except ValueError:
            print("Lütfen sayısal değerler girin.")

    elif choice == "3":
        cart.show_cart()

    elif choice == "4":
        try:
            p_id = int(input("Sepetten çıkarılacak Ürün ID: "))
            product = next((p for p in products if p.product_id == p_id), None)
            print(cart.remove_item(product))
        except ValueError:
            print("Lütfen geçerli bir ID girin.")

    elif choice == "5":
        print("Çıkış yapılıyor...")
        break
    else:
        print("Geçersiz seçim.")
