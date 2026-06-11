""" 
    CHỨC NĂNG 1 :
        + Nạp tiền vào ví
        + Khởi tạo số tiền trong ví ban đầu bằng 0
        + Tạo log 
        +

 """
import logging

balance = 0

logging.basicConfig(
    filename="momo_log.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def deposit():
    global balance

    try:
        amount = int(input("Mời bạn nhập số tiền muốn nạp: "))

        if amount <= 0:
            logging.error(
                f"InvalidAmountError: Attempted to process "
                f"{amount} VND"
            )
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            return

        balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {balance}"
        )

        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư hiện tại: {balance:,} VND")

    except ValueError:
        logging.error(
            "ValueError: Invalid numeric input for deposit."
        )
        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")


def check_phone(phone):
    if (
        len(phone) != 10
        or not phone.isdigit()
        or not phone.startswith("0")
    ):
        return False

    return True


def transfer():
    global balance

    phone_number = input(
        "Mời nhập số điện thoại người nhận: "
    )

    if not check_phone(phone_number):
        logging.error("Invalid phone number.")
        print("Lỗi: Số điện thoại không hợp lệ.")
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        if amount <= 0:
            logging.error(
                f"InvalidAmountError: Attempted to "
                f"process {amount} VND."
            )
            print(
                "Lỗi: Số tiền giao dịch phải lớn hơn 0."
            )
            return

        if amount > balance:
            logging.error(
                f"InsufficientBalanceError: "
                f"Attempted to transfer {amount} VND "
                f"with balance {balance} VND."
            )
            print(
                "Giao dịch thất bại: "
                "Số dư của bạn không đủ."
            )
            print(
                f"Số dư hiện tại: {balance:,} VND"
            )
            return

        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone_number}"
            )

        balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND "
            f"to {phone_number}. "
            f"Current Balance: {balance}"
        )

        print(
            f"Chuyển tiền thành công tới số "
            f"điện thoại {phone_number}."
        )
        print(
            f"Số tiền đã chuyển: {amount:,} VND"
        )
        print(
            f"Số dư còn lại: {balance:,} VND"
        )

    except ValueError:
        logging.error(
            "ValueError: Invalid numeric input "
            "for transfer."
        )
        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")


def show_balance():
    logging.info(
        f"Balance checked. Current Balance: {balance}"
    )

    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {balance:,} VND")


while True:
    print(
        """
========== VÍ MOMO GIẢ LẬP ==========
1. Nạp tiền vào ví
2. Chuyển tiền
4. Xem số dư tài khoản
5. Thoát chương trình
====================================
"""
    )

    choice = input("Mời bạn nhập lựa chọn: ")

    if choice == "1":
        deposit()

    elif choice == "2":
        transfer()

    elif choice == "4":
        show_balance()

    elif choice == "5":
        logging.info("System shutdown")
        print("Cảm ơn bạn đã sử dụng dịch vụ.")
        break

    else:
        print("Lựa chọn không hợp lệ.")