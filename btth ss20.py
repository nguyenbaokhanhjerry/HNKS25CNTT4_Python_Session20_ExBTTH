# Phân tích
# ticket_db -> danh sách vé
# ticket -> một vé
# seat -> tuple chứa khu vực và số ghế
# Ví dụ:
# ("A", 12)
# Vì sao dùng Tuple cho seat?
# -> Tuple không thể sửa trực tiếp.
# Sai:
# ticket["seat"][1] = 10
# Lỗi:
# TypeError
# Đúng:
# ticket["seat"] = ("B", 10)
# Exception Handling
# ValueError:
# Người dùng nhập chữ thay vì số
# KeyError:
# Dictionary bị thiếu key
# Logging:
# Ghi lại hoạt động hệ thống
# Unit Test:
# Kiểm tra hàm calculate_total_revenue()



import logging
logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]
def display_tickets(tickets):
    print("\n--- DANH SÁCH VÉ ---")
    if len(tickets) == 0:
        print("Hiện chưa có vé nào trong hệ thống.")
        return
    print("Mã Vé | Tên Khách Hàng | Giá Vé | Chỗ Ngồi | Trạng Thái")
    print("-" * 60)
    for ticket in tickets:
        try:
            status = ticket["status"]
            if status == "Cancelled":
                status += " [ĐÃ HỦY]"
            seat = f"{ticket['seat'][0]}-{ticket['seat'][1]}"
            print(
                f"{ticket['ticket_id']} | "
                f"{ticket['buyer_name']} | "
                f"{ticket['price']} | "
                f"{seat} | "
                f"{status}"
            )
        except KeyError as error:
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(f"Missing key while displaying ticket: {error}")
    logging.info("User viewed ticket list.")
def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip()
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return
    buyer_name = input("Nhập tên khách hàng: ").strip()
    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")
    row = input("Nhập khu vực ghế: ").strip().upper()
    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))
            if seat_number <= 0:
                print("Số ghế phải lớn hơn 0.")
                continue
            break
        except ValueError:
            print("Số ghế phải là số nguyên.")
    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (row, seat_number)
    }
    tickets.append(new_ticket)
    print(
        f"Thành công: Đã đặt vé {ticket_id} "
        f"cho khách hàng {buyer_name}."
    )
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")
def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            new_row = input("Nhập khu vực ghế mới: ").strip().upper()
            while True:
                try:
                    new_number = int(input("Nhập số ghế mới: "))
                    break
                except ValueError:
                    print("Số ghế phải là số nguyên. Vui lòng nhập lại.")
            ticket["seat"] = (
                new_row,
                new_number
            )
            print(
                f"Thành công: Đã đổi chỗ vé "
                f"{ticket_id} sang "
                f"{new_row}-{new_number}."
            )
            logging.info(
                f"Seat changed for ticket "
                f"{ticket_id} to "
                f"{new_row}-{new_number}"
            )
            return
    print(f"Không tìm thấy vé mang mã {ticket_id}.")
    logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            if ticket["status"] == "Cancelled":
                print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó.")
                return
            ticket["status"] = "Cancelled"
            print(f"Thành công: Vé {ticket_id} đã được hủy.")
            logging.warning(f"Ticket {ticket_id} has been cancelled.")
            return
    print(f"Không tìm thấy vé mang mã {ticket_id}.")
    logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
def calculate_total_revenue(ticket_list):
    total = 0.0
    for ticket in ticket_list:
        if ticket["status"] == "Booked":
            total += ticket["price"]
    return total
def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")
    booked_count = 0
    cancelled_count = 0
    try:
        for ticket in tickets:
            if ticket["status"] == "Booked":
                booked_count += 1
            elif ticket["status"] == "Cancelled":
                cancelled_count += 1
        total_revenue = calculate_total_revenue(
            tickets
        )
        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {total_revenue}")
        logging.info(f"Revenue report generated. Total: {total_revenue}")
    except KeyError as error:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")
        logging.error(f"Missing key while calculating revenue: {error}")
if __name__ == "__main__":
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")
        choice = input("Chọn chức năng (1-6): ")
        match choice:
            case "1":
                display_tickets(ticket_db)
            case "2":
                book_ticket(ticket_db)
            case "3":
                change_seat(ticket_db)
            case "4":
                cancel_ticket(ticket_db)
            case "5":
                calculate_revenue(ticket_db)
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
                logging.info("Ticket management system closed.")
                break
            case _:
                print("Lựa chọn không hợp lệ.")
                logging.warning("Invalid menu choice selected")