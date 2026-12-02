from core.utils import (
    clear_screen,
    pause_screen,
    print_header,
    ask_select,
    ask_confirm
)
from core.database import (
    load_menu,
    load_users,
    load_orders
)
from auth.auth import change_password
from admin.catalog import manage_menu_catalog
from admin.cashiers import manage_cashiers
from admin.reports import manage_reports

def menu_admin(user_session=None):
    admin_name = user_session['nama'] if user_session and user_session.get('nama') else "Admin"
    while True:
        clear_screen()
        menu_count = len(load_menu())
        users_df = load_users()
        cashier_count = len(users_df[users_df['role'] == 'kasir'])
        order_count = len(load_orders())

        stats_str = f"Menu: {menu_count} | Kasir: {cashier_count} | Pesanan: {order_count}"
        print_header(
            "ADMIN / PEMILIK KEDAI",
            subtitle_lines=[f"          Selamat Bertugas : {admin_name}"],
            stats_line=stats_str
        )

        selected_menu = ask_select(
            "Silakan pilih menu kelola:",
            choices=[
                "1. Kelola Katalog Menu (CRUD)",
                "2. Kelola Akun Kasir",
                "3. Laporan & Riwayat Penjualan",
                "4. Ganti Password Akun",
                "0. Logout (Kembali ke Menu Utama)"
            ]
        )

        if selected_menu is None or selected_menu.startswith("0"):
            confirmed = ask_confirm("Konfirmasi logout dari sesi Admin?")
            if confirmed:
                print("\n[INFO] Berhasil logout dari menu admin.")
                break
            continue
        elif selected_menu.startswith("1"):
            manage_menu_catalog()
        elif selected_menu.startswith("2"):
            manage_cashiers()
        elif selected_menu.startswith("3"):
            manage_reports()
        elif selected_menu.startswith("4"):
            if user_session:
                change_password(user_session)
            else:
                print("[ERROR] Sesi pengguna tidak ditemukan.")
                pause_screen()
