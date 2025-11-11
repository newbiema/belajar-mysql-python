from services import db
from rich.console import Console
from rich.table import Table


# import mysql.connector

# CREATE
def create():
    cursor = db.my_db.cursor()
    nama = input("Masukkan nama: ")
    alamat = input("Masukkan alamat: ")
    no_hp = int(input("Masukkan no_hp: "))
    query = "INSERT INTO user (nama, alamat, no_hp) VALUES (%s, %s, %s)"
    val = (nama, alamat, no_hp)
    cursor.execute(query, val)
    db.my_db.commit()
    print(f"{cursor.rowcount} data berhasil ditambahkan.")
    read()
    
# READ
def read():
    cursor = db.my_db.cursor()
    cursor.execute("SELECT * FROM user")
    print("Data dalam tabel user:")
    console = Console()
    tabel_user = Table(title="Daftar User")
    tabel_user.add_column("ID", style="cyan", no_wrap=True)
    tabel_user.add_column("Nama", style="magenta")
    tabel_user.add_column("Alamat", style="green")
    tabel_user.add_column("No HP", justify="right", style="yellow")
    for (id, nama, alamat, no_hp) in cursor:
        tabel_user.add_row(str(id), nama, alamat, str(no_hp))
    console.print(tabel_user)
    
#UPDATE 
def update():
    
    cursor = db.my_db.cursor()
    id = int(input("Masukkan ID user yang akan diupdate: "))
    # simpan data buat cek ada atau nggak
    data = cursor.execute("SELECT * FROM user WHERE id = %s", (id,))
    result = cursor.fetchone()
    if result is None:
        print("Data dengan ID tersebut tidak ditemukan.")
        return
    query = "UPDATE user SET nama = %s, alamat = %s, no_hp = %s WHERE id = %s"
    nama = input("Masukkan nama baru: ")
    alamat = input("Masukkan alamat baru: ")
    no_hp = int(input("Masukkan no_hp baru: "))
    val = (nama, alamat, no_hp, id)
    cursor.execute(query, val)
    db.my_db.commit()
    print(f"{cursor.rowcount} data berhasil diupdate.")
    read()

# DELETE

def delete():
    cursor = db.my_db.cursor()
    id = int(input("Masukkan ID user yang akan dihapus: "))
    # simpan data buat cek ada atau nggak
    data = cursor.execute("SELECT * FROM user WHERE id = %s", (id,))
    result = cursor.fetchone()
    if result is None:
        print("Data dengan ID tersebut tidak ditemukan.")
        return
    query = "DELETE FROM user WHERE id = %s"
    val = (id,)
    cursor.execute(query, val)
    db.my_db.commit()
    print(f"{cursor.rowcount} data berhasil dihapus.")
    read()



# fungsi menu
def menu():
    while True:
        read()
        print("\nMenu:")
        print("1. Create")
        print("2. Read")
        print("3. Update")
        print("4. Delete")
        print("5. Exit")
        choice = input("Pilih menu (1-5): ")
        
        if choice == '1':
            create()
        elif choice == '2':
            read()
        elif choice == '3':
            update()
        elif choice == '4':
            delete()
        elif choice == '5':
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")
            
menu()