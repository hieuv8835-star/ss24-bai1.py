class CoffeeOrder:
    """
    Hệ thống quản lý hóa đơn Rikkei Coffee.
    Áp dụng OOP: Encapsulation, Classmethod, Property.
    """

    # Class attribute (VAT dùng chung toàn hệ thống)
    vat_rate = 0.10

    def __init__(self, table_number: str):
        self.table_number = table_number
        self.__total_amount = 0  # Encapsulation (private attribute)

    def add_item(self, price: float):
        """
        Thêm món vào hóa đơn.

        Args:
            price (float): giá món ăn (phải > 0)
        """
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        """
        Cho phép đọc tổng tiền an toàn (read-only).
        Không cho phép sửa từ bên ngoài.
        """
        return self.__total_amount

    def calculate_final_bill(self):
        """
        Tính tổng tiền sau thuế VAT.

        Returns:
            float: tổng tiền đã gồm VAT
        """
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate: float):
        """
        Cập nhật thuế VAT cho toàn hệ thống.

        Args:
            new_rate (float): mức VAT mới (0 -> 1)
        """
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate


# =========================
# TEST SYSTEM
# =========================

# Tạo hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Thêm món
order_table1.add_item(50000)
order_table2.add_item(30000)

print("=== TRƯỚC KHI UPDATE VAT ===")
print("Bàn 1:", order_table1.total_amount)
print("Bàn 2:", order_table2.total_amount)
print("VAT:", CoffeeOrder.vat_rate)

# Thử hack hệ thống (bị chặn logic)
try:
    order_table1.total_amount = 0
except AttributeError:
    print("\n[SECURITY] Không thể sửa trực tiếp tổng tiền!")

# Cập nhật VAT toàn hệ thống
CoffeeOrder.update_vat_rate(0.08)

print("\n=== SAU KHI UPDATE VAT ===")
print("VAT Bàn 1:", order_table1.vat_rate)
print("VAT Bàn 2:", order_table2.vat_rate)

print("\nTổng tiền Bàn 1 sau VAT:", order_table1.calculate_final_bill())
print("Tổng tiền Bàn 2 sau VAT:", order_table2.calculate_final_bill())