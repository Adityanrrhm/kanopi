import sys
from core.utils import clear_screen, pause_screen, print_header, ask_select
from auth.auth import login
from admin.admin import menu_admin
from kasir.kasir import menu_kasir

def main_menu():
    while True:
        clear_screen()
        print_header(
            "KANOPI - POS KEDAI KULINER",
            stats_line="Sistem Kasir & Inventori Kedai UMKM"
        )

        selected_option = ask_select(
            "Silakan pilih opsi masuk:",
            choices=[
                "1. Masuk sebagai Kasir / Karyawan",
                "2. Masuk sebagai Pemilik Kedai (Admin)",
                "0. Keluar Aplikasi"
            ]
        )

        if selected_option is None or selected_option.startswith("0"):
            print("\n[INFO] Terima kasih telah menggunakan KANOPI POS Kedai. Sampai jumpa.")
            sys.exit()
        elif selected_option.startswith("1"):
            user_session = login()
            if user_session:
                user_role = user_session.get('role')
                if user_role == 'kasir':
                    print("\n[INFO] Akun ini adalah Kasir. Mengalihkan ke menu Kasir...")
                    pause_screen()
                    menu_kasir(user_session)
                else:
                    print("\n[ERROR] Hak akses role pengguna tidak valid.")
                    pause_screen()
        elif selected_option.startswith("2"):
            user_session = login()
            if user_session:
                user_role = user_session.get('role')
                if user_role == 'admin':
                    print("\n[INFO] Akun ini adalah Pemilik/Admin. Mengalihkan ke menu Admin...")
                    pause_screen()
                    menu_admin(user_session)
                else:
                    print("\n[ERROR] Hak akses role pengguna tidak valid.")
                    pause_screen()

if __name__ == "__main__":
    main_menu()