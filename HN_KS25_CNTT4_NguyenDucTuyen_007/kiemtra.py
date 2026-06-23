from tabulate import tabulate


class LibraryBorrow:
    def __init__(
        self, id, reader_name, book_name, borrow_days, late_days, fine_per_day
    ):
        self.id = id
        self.reader_name = reader_name
        self.book_name = book_name
        self.borrow_days = borrow_days
        self.late_days = late_days
        self.fine_per_day = fine_per_day

        self.total_fine = 0
        self.fine_type = ""

        self.calculate_fine()
        self.classify_fine()

    def calculate_fine(self):
        self.total_fine = self.late_days * self.fine_per_day

    def classify_fine(self):
        if self.total_fine == 0:
            return "Không phạt"
        elif 0 < self.total_fine < 50000:
            return "Nhẹ"
        elif 50000 <= self.total_fine < 200000:
            return "Trung bình"
        else:
            return "Nặng"


class LibraryBorrowManager:
    def __init__(self):
        self.borrow_records = []

    def find_borrow_record_id(self, borrow_record_id):
        for id in self.borrow_records:
            if id == borrow_record_id:
                return borrow_record_id
        return None

    def add_borrow_records(self):
        while True:
            id = input("Nhập vào mã phiếu mượn: ").strip().upper()
            if id == "":
                print("Mã phiếu mượn không được để trống")
                continue
            else:
                break
        while True:
            reader_name = input("Nhập vào họ tên bạn đọc: ").strip().title()
            if reader_name == "":
                print("Họ tên bạn đọc không được để trống")
                continue
            else:
                break
        while True:
            book_name = input("Nhập vào tên sách: ").strip()
            if book_name == "":
                print("Tên sách không được để trống")
                continue
            else:
                break
        while True:
            try:
                borrow_days = int(input("Nhập vào số ngày đã mượn: "))
                if not (1 <= borrow_days <= 365):
                    print("Số ngày đã mượn phải là số nguyên từ 1 đến 365")
                    continue
            except:
                print("Số ngày nhập vào không hợp lệ")
                continue
            else:
                break
        while True:
            try:
                late_days = int(input("Nhập vào số ngày đã trễ hạn: "))
                if not (0 <= late_days <= 365):
                    print("Số ngày đã trễ hạn phải là số nguyên từ 0 đến 365")
                    continue
                elif not (late_days < borrow_days):
                    print("Số ngày trễ hạn không được lớn hơn số ngày đã mượn")
            except:
                print("Số ngày nhập vào không hợp lệ")
                continue
            else:
                break
        while True:
            try:
                fine_per_day = int(input("Nhập vào số tiền phạt mỗi ngày trễ: "))
                if fine_per_day < 0:
                    print("Tiền phạt mỗi ngày trễ phải lớn hơn hoặc bằng 0")
                    continue
            except:
                print("Số tiền nhập vào không hợp lệ")
                continue
            else:
                break

        new_borrow_record = LibraryBorrow(
            id,
            reader_name,
            book_name,
            borrow_days,
            late_days,
            fine_per_day,
        )

        self.borrow_records.append(new_borrow_record)
        print("Thêm phiếu mượn thành công")

    def show_all(self):
        if not self.borrow_records:
            print("Danh sách phiếu mượn đang rỗng!")
            return

        data = []
        print("Danh sách phiếu mượn")
        for borrow in self.borrow_records:
            data.append(
                [
                    borrow.id,
                    borrow.reader_name,
                    borrow.book_name,
                    borrow.borrow_days,
                    borrow.late_days,
                    borrow.fine_per_day,
                    borrow.calculate_fine,
                    borrow.classify_fine,
                ]
            )
            headers = [
                "Mã phiếu mượn",
                "Tên bạn đọc",
                "Tên sách"
                "Ngày mượn"
                "Số ngày đã trễ hạn"
                "Số tiền phạt mỗi ngày"
                "Tổng số tiền phạt"
                "Phân loại mức phạt",
            ]

        print(tabulate(data, headers=headers, tablefmt="grid"))

    def update_borrow_record():
        pass


def main():
    main = LibraryBorrowManager()
    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách phiếu mượn
2. Thêm phiếu mượn mới
3. Cập nhật phiếu mượn
4. Xóa phiếu mượn
5. Tìm kiếm phiếu mượn
6. Thoát
=====================================
Nhập lựa chọn của bạn: """)
        match choice:
            case "1":
                main.show_all()
            case "2":
                main.add_borrow_records()
            case "6":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
