import logging
logging.basicConfig(
    filename="smart_energy.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

product_db = [
    {"product_id": "P01", "product_name": "Coca Cola", "price": 15000, "quantity": 15},
    {"product_id": "P02", "product_name": "Pepsi", "price": 12000, "quantity": 20},
    {"product_id": "P03", "product_name": "Sprite", "price": 20000, "quantity": 18}
]

def case_1():
    if len(product_db) == 0:
        print("Danh sách trống")
        return
    print("STT | ID  | TÊN SẢN PHẨM | GIÁ | SỐ LƯỢNG")
    for i, product in enumerate(product_db):
        print(f"{i+1} | {product['product_id']} | {product['product_name']} | {product['price']} | {product['quantity']}")
        logging.info("User viewed product list")


def case_2():
    while True:
        new_id = input("Nhập mã sản phẩm: ").strip().upper()
        if any(p["product_id"] == new_id for p in product_db):
            print("Mã sản phẩm không được trùng")
            logging.warning(f"Duplicate product ID {new_id}")
        else:
            break
    new_name = input("Nhập tên sản phẩm: ")
    while True:
        try:
            new_price = int(input("Nhập giá sản phẩm: "))
            if new_price < 0:
                print("Giá phải > 0")
                continue
            break
        except:
            print("Giá phải là số")
            logging.warning("Invalid price input")

    while True:
        try:
            new_amount = int(input("Nhập số lượng: "))
            if new_amount < 0:
                print("Số lượng phải > 0")
                continue
            break
        except:
            print("Số lượng phải là số")
            logging.warning("Invalid quantity input")

    product_db.append({
        "product_id": new_id,
        "product_name": new_name,
        "price": new_price,
        "quantity": new_amount
    })
    print("Thêm thành công")
    logging.info(f"Added product {new_id}")

def case_3():
    search = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
    for i, product in enumerate(product_db):
        if product["product_id"] == search:
            new_name = input("Nhập tên mới: ")
            while True:
                try:
                    new_price = int(input("Nhập giá mới: "))
                    if new_price < 0:
                        continue
                    break
                except:
                    print("Giá phải là số")
            while True:
                try:
                    new_amount = int(input("Nhập số lượng mới: "))
                    if new_amount < 0:
                        continue
                    break
                except:
                    print("Số lượng phải là số")
            product_db[i]["product_name"] = new_name
            product_db[i]["price"] = new_price
            product_db[i]["quantity"] = new_amount
            print("Cập nhật thành công")
            logging.info(f"Updated product {search}")
            return
    print("Không tìm thấy sản phẩm")
    logging.warning(f"Product {search} not found")
while True:
    print("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm
3. Cập nhật sản phẩm
4. Thoát
""")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except:
        print("Nhập số hợp lệ")
        continue

    match choice:
        case 1:
            case_1()
        case 2:
            case_2()
        case 3:
            case_3()
        case 4:
            print("Thoát chương trình")
            logging.info("System closed")
            break