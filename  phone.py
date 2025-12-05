class Phone:
    def __init__(self, brand: str, model: str, price: int, color: str, storage_gb: int, is_in_stock: bool):
        self.brand = brand
        self.model = model
        self.price = price
        self.color = color
        self.storage_gb = storage_gb
        self.is_in_stock = is_in_stock
        
    def get_full_name(self) -> str:
        return f'{self.brand} {self.model}'
    
    def apply_discount(self, discount_percent: float) -> None:
        self.price -= self.price * (discount_percent / 100)

    def check_availability(self) -> str:
        return 'В наличии' if self.is_in_stock else 'Нет в наличии'
    
    def  __str__(self) -> str:
        return f'''
            {self.get_full_name()}
            Цена: {self.price} руб
            Цвет: {self.color}
            Память: {self.storage_gb} ГБ
            {self.check_availability()}
            '''

p1 = Phone('Apple', 'iPhone 13', 35000, 'синий', 128, True)
p2 = Phone('Samsung', 'Galaxy S25', 150000, 'черный титан', 256, True)
p3 = Phone('Nokia', '3310', 1500, 'синий', 1, False)

print(p3)
p3.apply_discount(15)
print(p3)
print(p2.get_full_name())
print(p1.check_availability())