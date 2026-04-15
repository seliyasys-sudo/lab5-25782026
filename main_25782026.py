# main_25782026.py
from sensor_ops.node import SensorNode

registered_nodes = []
sensor_logs = []


def tambah_node():
    print("\n--- TAMBAH NODE ---")
    node_id = input("Masukkan ID sensor: ")

    for node in registered_nodes:
        if node.node_id == node_id:
            print("ID sudah ada!")
            return

    new_node = SensorNode(node_id)
    registered_nodes.append(new_node)
    print(f"Berhasil tambah: {new_node.node_id}")


def lihat_node():
    print("\n--- DAFTAR NODE ---")
    if not registered_nodes:
        print("Belum ada node!")
        return
    for i, node in enumerate(registered_nodes, 1):
        print(f"{i}. {node.node_id} - {node.status}")


def baca_sensor():
    print("\n--- PEMBACAAN SENSOR ---")
    if not registered_nodes:
        print("Belum ada node!")
        return

    for i, node in enumerate(registered_nodes, 1):
        print(f"{i}. {node.node_id}")

    try:
        pilih = int(input("Pilih nomor node: ")) - 1
        if pilih < 0 or pilih >= len(registered_nodes):
            print("Pilihan tidak valid!")
            return

        node = registered_nodes[pilih]
        print(f"Membaca sensor {node.node_id}...")

        suhu, kelembapan = node.baca_sensor()

        sensor_logs.append({
            'node_id': node.node_id,
            'suhu': suhu,
            'kelembapan': kelembapan,
            'status': 'SUCCESS'
        })

        print(f"Hasil: Suhu = {suhu}°C, Kelembapan = {kelembapan}%")

    except ValueError:
        print("Masukkan angka yang valid!")
    except Exception as e:
        sensor_logs.append({
            'node_id': node.node_id if 'node' in locals() else 'unknown',
            'suhu': None,
            'kelembapan': None,
            'status': 'ERROR'
        })
        print(f"ERROR: {e}")


def lihat_riwayat():
    print("\n--- RIWAYAT PEMBACAAN ---")
    if not sensor_logs:
        print("Belum ada riwayat pembacaan!")
        return

    for i, log in enumerate(sensor_logs, 1):
        suhu = f"{log['suhu']}°C" if log['suhu'] else "-"
        kelembapan = f"{log['kelembapan']}%" if log['kelembapan'] else "-"
        print(f"{i}. {log['node_id']} - {suhu} - {kelembapan} - "
              f"{log['status']}")


def menu():
    while True:
        print("\n" + "=" * 50)
        print("       SMART ENVIRONMENT NODE SIMULATOR")
        print("=" * 50)
        print("| 1. Tambah Node                      |")
        print("| 2. Lihat Node                       |")
        print("| 3. Baca Sensor                      |")
        print("| 4. Lihat Riwayat                    |")
        print("| 5. Keluar                           |")
        print("=" * 50)
        pilih = input("Pilih menu (1-5): ")

        if pilih == '1':
            tambah_node()
        elif pilih == '2':
            lihat_node()
        elif pilih == '3':
            baca_sensor()
        elif pilih == '4':
            lihat_riwayat()
        elif pilih == '5':
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    menu()
