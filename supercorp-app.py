import os
import mysql.connector
from mysql.connector import errorcode
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from datetime import datetime

# -------------------------
# FUNGSI-FUNGSI CONFIG
# -------------------------
SQL_FILENAME = "supercorp-database.sql"

def get_server_connection(host: str, user: str, password: str):
    """Return mysql.connector connection tanpa harus memilih database."""
    return mysql.connector.connect(host=host, user=user, password=password, autocommit=True)

def get_db_connection(host: str, user: str, password: str, database: str):
    """Return mysql.connector connection dengan memilih database."""
    return mysql.connector.connect(host=host, user=user, password=password, database=database)

def execute_sql_file_on_server(sql_file_path: str, conn):
    """
    Jalankan file SQL multi-pernyataan menggunakan koneksi server (tanpa db default).

    """
    if not os.path.exists(sql_file_path):
        print(f"[ERROR] File SQL tidak ditemukan: {sql_file_path}")
        return False

    cursor = conn.cursor()
    with open(sql_file_path, 'r', encoding='utf-8') as f:
        sql = f.read()

    try:
        for result in cursor.execute(sql, multi=True):
            # iterate ke results untuk memastikan
            pass
        print("[INFO] SQL file berhasil dieksekusi.")
        return True
    except mysql.connector.Error as err:
        print(f"[ERROR] Gagal mengeksekusi SQL file: {err}")
        return False
    finally:
        cursor.close()

def query_to_df(conn, query, params=None):
    cursor = conn.cursor(dictionary=True)
    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)
    rows = cursor.fetchall()
    return pd.DataFrame(rows)

# -------------------------
# FUNGSI-FUNGSI DARI FITUR YANG ADA
# -------------------------
def tampilkan_data(conn):
    """Fitur Read Table: menampilkan seluruh data karyawan."""
    print("\n=== MENAMPILKAN DATA KARYAWAN ===")
    try:
        df = query_to_df(conn, "SELECT * FROM karyawan ORDER BY karyawan_id;")
        if df.empty:
            print("Tidak ada data di tabel karyawan.")
            return
        # Tampilkan semua rows
        pd.set_option('display.max_rows', None)
        pd.set_option('display.max_columns', None)
        print(df.to_string(index=False))
        # reset pandas options
        pd.reset_option('display.max_rows')
        pd.reset_option('display.max_columns')
    except Exception as e:
        print(f"[ERROR] Gagal mengambil data: {e}")

def hitung_statistik(conn):
    """Fitur Show Statistik: menanyakan kolom numerik dan menghitung statistik dasar."""
    numeric_cols = ['usia','gaji','pengalaman_bekerja','skor_performance']
    print("\n=== HITUNG RATA-RATA / STATISTIK ===")
    print("Pilih data numerik yang ingin dihitung statistiknya:")
    for i, col in enumerate(numeric_cols, start=1):
        print(f"{i}. {col}")
    try:
        choice = int(input(f"Masukkan pilihan Anda (1-{len(numeric_cols)}): ").strip())
        if not (1 <= choice <= len(numeric_cols)):
            print("Pilihan tidak valid.")
            return
        col = numeric_cols[choice-1]
        query = f"SELECT `{col}` FROM karyawan WHERE `{col}` IS NOT NULL;"
        df = query_to_df(conn, query)
        if df.empty:
            print("Tidak ada data untuk kolom ini.")
            return
        series = df[col].astype(float)
        print(f"\nStatistik untuk kolom '{col}':")
        print(f"Jumlah Total      : {series.count()}")
        print(f"Rata-rata (Mean)  : {series.mean():.2f}")
        print(f"Nilai Minimum     : {series.min():.2f}")
        print(f"Nilai Maximum     : {series.max():.2f}")
        print(f"Standar Deviasi   : {series.std(ddof=0):.2f}")
    except ValueError:
        print("Input tidak valid (harus angka).")
    except Exception as e:
        print(f"[ERROR] {e}")

def tampilkan_visualisasi(conn):
    """Fitur Data Visualization: tanya kolom kategorikal ke user dan tampilkan bar chart jumlah per kategori."""
    categorical_cols = ['nama_departemen','gender','jabatan','departemen_id']
    print("\n=== VISUALISASI DATA (BAR CHART JUMLAH PER KATEGORI) ===")
    print("Pilih data untuk divisualisasikan (jumlah per kategori):")
    for i, col in enumerate(categorical_cols, start=1):
        print(f"{i}. {col}")
    try:
        choice = int(input(f"Masukkan pilihan Anda (1-{len(categorical_cols)}): ").strip())
        if not (1 <= choice <= len(categorical_cols)):
            print("Pilihan tidak valid.")
            return
        col = categorical_cols[choice-1]
        df = query_to_df(conn, f"SELECT `{col}` FROM karyawan WHERE `{col}` IS NOT NULL;")
        if df.empty:
            print("Tidak ada data untuk kolom ini.")
            return

        # Menampilkan visualisasi data
        plt.figure(figsize=(10,6))
        sns.countplot(data=df, x=col, order=df[col].value_counts().index)
        plt.title(f"Jumlah Karyawan per '{col}'")
        plt.xlabel(col)
        plt.ylabel("Jumlah Karyawan")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()

        # Save hasil ke PNG di folder
        out_fname = f"visual_{col}.png"
        plt.savefig(out_fname)
        print(f"[INFO] Visualisasi disimpan ke file: {out_fname}")

        #Menampilkan data di pop up baru
        try:
            plt.show()
        except Exception:
            print("[INFO] Tidak dapat menampilkan plot. File PNG sudah disimpan.")
        plt.close()
    except ValueError:
        print("Input tidak valid (harus angka).")
    except Exception as e:
        print(f"[ERROR] {e}")

def tambah_data(conn):
    """Fitur Add Data: menambahkan data karyawan baru."""
    print("\n=== TAMBAH KARYAWAN BARU ===")
    cursor = conn.cursor()
    try:
        nama = input("Nama: ").strip()
        if not nama:
            print("Nama tidak boleh kosong.")
            return

        # usia
        usia = input("Usia (angka): ").strip()
        if not usia.isdigit():
            print("Usia harus angka.")
            return
        usia = int(usia)

        # gender
        genders = ['Laki-laki','Perempuan']
        print("Pilih gender:")
        for i,g in enumerate(genders, start=1):
            print(f"{i}. {g}")
        g_choice = input(f"Masukkan pilihan (1-{len(genders)}): ").strip()
        if not g_choice.isdigit() or not (1 <= int(g_choice) <= len(genders)):
            print("Pilihan gender tidak valid.")
            return
        gender = genders[int(g_choice)-1]

        #departemen
        deps_df = query_to_df(conn, "SELECT departemen_id, nama_departemen FROM departemen ORDER BY departemen_id;")
        if deps_df.empty:
            print("Tidak ada data departemen. Tambahkan departemen dulu di database.")
            return
        print("Daftar Departemen:")
        for _, row in deps_df.iterrows():
            print(f"{int(row['departemen_id'])}. {row['nama_departemen']}")
        dep_id_input = input("Pilih departemen_id dari daftar di atas (angka): ").strip()
        if not dep_id_input.isdigit():
            print("departemen_id harus angka.")
            return
        departemen_id = int(dep_id_input)
        # validasi apakah departemen ada
        if departemen_id not in deps_df['departemen_id'].tolist():
            print("departemen_id tidak ditemukan.")
            return

        # jabatan
        job_opts = ['Staff','Senior Staff','Supervisor','Manager']
        print("Pilih jabatan:")
        for i,j in enumerate(job_opts, start=1):
            print(f"{i}. {j}")
        j_choice = input(f"Masukkan pilihan (1-{len(job_opts)}): ").strip()
        if not j_choice.isdigit() or not (1 <= int(j_choice) <= len(job_opts)):
            print("Pilihan jabatan tidak valid.")
            return
        jabatan = job_opts[int(j_choice)-1]

        # gaji
        gaji_in = input("Gaji (angka, contoh 12000000): ").strip().replace(",", "")
        if not gaji_in.isdigit():
            print("Gaji harus angka.")
            return
        gaji = int(gaji_in)

        # pengalaman_bekerja
        pengalaman_in = input("Pengalaman Bekerja (tahun, angka): ").strip()
        if not pengalaman_in.isdigit():
            print("Pengalaman harus angka.")
            return
        pengalaman_bekerja = int(pengalaman_in)

        # skor_performance
        skor_in = input("Skor Performance (0-100): ").strip()
        if not skor_in.isdigit():
            print("Skor harus angka.")
            return
        skor_performance = int(skor_in)

        # tanggal_hire
        tanggal_in = input("Tanggal Hire (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(tanggal_in, "%Y-%m-%d")
            tanggal_hire = tanggal_in
        except ValueError:
            print("Format tanggal tidak valid. Gunakan YYYY-MM-DD.")
            return

        # get nama_departemen
        cursor.execute("SELECT nama_departemen FROM departemen WHERE departemen_id = %s", (departemen_id,))
        res = cursor.fetchone()
        if not res:
            print("Nama departemen tidak ditemukan, pembatalan.")
            return
        nama_departemen = res[0]

        # Insert into tabel karyawan
        insert_sql = """
            INSERT INTO karyawan
            (nama, usia, gender, departemen_id, jabatan, gaji, pengalaman_bekerja, skor_performance, tanggal_hire, nama_departemen)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(insert_sql, (nama, usia, gender, departemen_id, jabatan, gaji, pengalaman_bekerja, skor_performance, tanggal_hire, nama_departemen))
        conn.commit()
        print("[INFO] Data karyawan berhasil ditambahkan.")
    except Exception as e:
        print(f"[ERROR] Gagal menambahkan data: {e}")
        conn.rollback()
    finally:
        cursor.close()

def edit_data(conn):
    print("\n=== EDIT DATA KARYAWAN ===")
    print("Note: Lihat ID dan nama karyawan dulu di menu 'Tampilkan Data Karyawan'.")
    karyawan_id = input("Masukkan ID karyawan yang ingin diedit: ").strip()
    if not karyawan_id.isdigit():
        print("ID harus angka.")
        return
    karyawan_id = int(karyawan_id)

    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM karyawan WHERE karyawan_id=%s", (karyawan_id,))
    row = cursor.fetchone()
    if not row:
        print("Karyawan tidak ditemukan.")
        return

    print(f"Data lama: {row}")
    print("Pilih data yang ingin diubah:")
    fields = ['nama','usia','gender','jabatan','gaji','pengalaman_bekerja','skor_performance','tanggal_hire']
    for i,f in enumerate(fields,1):
        print(f"{i}. {f}")
    choice = input("Masukkan pilihan: ").strip()
    if not choice.isdigit() or not (1 <= int(choice) <= len(fields)):
        print("Pilihan tidak valid.")
        return
    field = fields[int(choice)-1]
    new_val = input(f"Masukkan nilai baru untuk {field}: ").strip()
    cursor.execute(f"UPDATE karyawan SET {field}=%s WHERE karyawan_id=%s", (new_val,karyawan_id))
    conn.commit()
    print("[INFO] Data berhasil diperbarui.")

def delete_data(conn):
    print("\n=== DELETE DATA KARYAWAN ===")
    print("Note: Lihat ID dan nama karyawan dulu di menu 'Tampilkan Data Karyawan'.")
    karyawan_id = input("Masukkan ID karyawan yang ingin dihapus: ").strip()
    if not karyawan_id.isdigit():
        print("ID harus angka.")
        return
    karyawan_id = int(karyawan_id)

    cursor = conn.cursor()
    cursor.execute("SELECT nama FROM karyawan WHERE karyawan_id=%s", (karyawan_id,))
    res = cursor.fetchone()
    if not res:
        print("Karyawan tidak ditemukan.")
        return
    nama = res[0]
    confirm = input(f"Apakah Anda yakin ingin menghapus {nama}? (ya/tidak): ").strip().lower()
    if confirm == "ya":
        cursor.execute("DELETE FROM karyawan WHERE karyawan_id=%s", (karyawan_id,))
        conn.commit()
        print("[INFO] Data berhasil dihapus.")
    else:
        print("Dibatalkan.")

def filter_data(conn):
    print("\n=== FILTER DATA BERDASARKAN KATEGORI ===")
    options = {'1':'nama_departemen','2':'gender','3':'jabatan'}
    for k,v in options.items():
        print(f"{k}. {v}")
    choice = input("Pilih kolom: ").strip()
    if choice not in options:
        print("Pilihan tidak valid.")
        return
    col = options[choice]
    df = query_to_df(conn, f"SELECT DISTINCT {col} FROM karyawan;")
    print("Kategori tersedia:")
    for i, val in enumerate(df[col],1):
        print(f"{i}. {val}")
    idx = input("Pilih kategori: ").strip()
    if not idx.isdigit() or not (1 <= int(idx) <= len(df)):
        print("Pilihan tidak valid.")
        return
    val = df[col].iloc[int(idx)-1]
    result = query_to_df(conn, f"SELECT * FROM karyawan WHERE {col}=%s", (val,))
    print(result.to_string(index=False))

def sorting_data(conn):
    print("\n=== SORTING DATA ===")
    cursor = conn.cursor()
    cursor.execute("DESCRIBE karyawan;")
    cols = [r[0] for r in cursor.fetchall()]
    for i,c in enumerate(cols,1):
        print(f"{i}. {c}")
    choice = input("Pilih kolom untuk sort: ").strip()
    if not choice.isdigit() or not (1 <= int(choice) <= len(cols)):
        print("Pilihan tidak valid.")
        return
    col = cols[int(choice)-1]
    order = input("Ascending (a) atau Descending (d)? ").strip().lower()
    order_sql = "ASC" if order=="a" else "DESC"
    df = query_to_df(conn, f"SELECT * FROM karyawan ORDER BY {col} {order_sql};")
    print(df.to_string(index=False))

def export_data(conn):
    print("\n=== EXPORT DATA ===")
    print("1. CSV")
    print("2. Excel")
    choice = input("Pilih format: ").strip()
    df = query_to_df(conn, "SELECT * FROM karyawan;")
    fname = f"export_karyawan_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    if choice=='1':
        df.to_csv(fname+".csv",index=False)
        print(f"Data diexport ke {fname}.csv")
    elif choice=='2':
        df.to_excel(fname+".xlsx",index=False)
        print(f"Data diexport ke {fname}.xlsx")
    else:
        print("Pilihan tidak valid.")

def simulasi_gaji(conn):
    print("\n=== SIMULASI KENAIKAN GAJI ===")
    print("Note: Lihat ID dan nama karyawan dulu di menu 'Tampilkan Data Karyawan'.")
    karyawan_id = input("Masukkan ID karyawan: ").strip()
    if not karyawan_id.isdigit():
        print("ID harus angka.")
        return
    karyawan_id = int(karyawan_id)

    df = query_to_df(conn, "SELECT nama,gaji FROM karyawan WHERE karyawan_id=%s", (karyawan_id,))
    if df.empty:
        print("Karyawan tidak ditemukan.")
        return
    nama, gaji = df.iloc[0]
    print(f"Karyawan: {nama}, Gaji saat ini: {gaji}")

    while True:
        tahun = input("Masukkan tahun simulasi (>=2025): ").strip()
        if not tahun.isdigit():
            print("Harus angka.")
            continue
        tahun = int(tahun)
        if tahun < 2025:
            print("Tahun harus >= 2025.")
            continue
        break

    tahun_now = 2025
    tahun_diff = tahun - tahun_now
    gaji_future = gaji * ((1.1)**tahun_diff) # kenaikan gaji 10% per tahun
    print(f"Gaji {nama} pada tahun {tahun} diperkirakan: {gaji_future:,.0f}")

def ranking_topn(conn):
    print("\n=== RANKING / TOP 10 ===")
    numeric_cols = ['gaji','skor_performance','pengalaman_bekerja','usia']
    for i,c in enumerate(numeric_cols,1):
        print(f"{i}. {c}")
    choice = input("Pilih kolom: ").strip()
    if not choice.isdigit() or not (1 <= int(choice) <= len(numeric_cols)):
        print("Pilihan tidak valid.")
        return
    col = numeric_cols[int(choice)-1]
    df = query_to_df(conn, f"SELECT nama,{col} FROM karyawan ORDER BY {col} DESC LIMIT 10;")
    print(df.to_string(index=False))

def laporan_dashboard(conn):
    print("\n=== LAPORAN DASHBOARD ===")
    df = query_to_df(conn,"SELECT * FROM karyawan;")
    total = len(df)
    avg_gaji = df['gaji'].mean()
    top_dept = df['nama_departemen'].value_counts().idxmax()
    avg_perf = df['skor_performance'].mean()
    print(f"Total karyawan           : {total}")
    print(f"Rata-rata gaji           : {avg_gaji:,.0f}")
    print(f"Departemen terbanyak     : {top_dept}")
    print(f"Rata-rata skor performa  : {avg_perf:.2f}")

def visualisasi_data2(conn):
    while True:
        print("\n=== MENU VISUALISASI DATA PLUS ===")
        print("1. Perbandingan Gaji Antar Departemen (Boxplot)")
        print("2. Tren Jumlah Karyawan per Tahun (Line Chart)")
        print("3. Heatmap Korelasi Antar Data Numerik")
        print("4. Stacked Bar Chart (Jumlah Karyawan per Departemen per Gender)")
        print("5. Pie Chart Proporsi Karyawan")
        print("6. Histogram Data Numerik Karyawan")
        print("0. Kembali ke Menu Utama")

        choice = input("Pilih jenis visualisasi: ")

        if choice == "1":
            df = query_to_df(conn, """
                SELECT d.nama_departemen, k.gaji 
                FROM karyawan k 
                JOIN departemen d ON k.departemen_id = d.departemen_id
            """)

         # pastikan gaji numerik
            df["gaji"] = pd.to_numeric(df["gaji"], errors="coerce")
            
            # tampilkan visualisasi data
            plt.figure(figsize=(8,6))
            sns.boxplot(x="nama_departemen", y="gaji", data=df)
            plt.xticks(rotation=45)
            plt.ylabel("Gaji (Rp)")
            plt.title("Perbandingan Gaji Antar Departemen")
            plt.tight_layout()
            plt.show()

        elif choice == "2":
            df = query_to_df(conn, "SELECT tanggal_hire FROM karyawan")
            df['tahun'] = pd.to_datetime(df['tanggal_hire']).dt.year
            trend = df.groupby('tahun').size().reset_index(name='jumlah_karyawan')
            plt.plot(trend['tahun'], trend['jumlah_karyawan'], marker='o')
            # tampilkan visualisasi data
            plt.figure(figsize=(8,6))
            plt.plot(trend["tahun"], trend["jumlah_karyawan"], marker="o")
            plt.title("Tren Jumlah Karyawan per Tahun")
            plt.xlabel("Tahun")
            plt.ylabel("Jumlah Karyawan")
            plt.grid(True)
            plt.show()

        elif choice == "3":
            df = query_to_df(conn, "SELECT usia, gaji, pengalaman_bekerja, skor_performance FROM karyawan")
            corr = df.corr(numeric_only=True)
            # tampilkan visualisasi data
            plt.figure(figsize=(8,6))
            sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
            plt.title("Heatmap Korelasi Data Numerik")
            plt.show()

        elif choice == "4":
            df = query_to_df(conn, """
                SELECT d.nama_departemen, k.gender 
                FROM karyawan k 
                JOIN departemen d ON k.departemen_id=d.departemen_id
            """)
            grouped = df.groupby(["nama_departemen","gender"]).size().reset_index(name="jumlah")
            pivot = grouped.pivot(index="nama_departemen", columns="gender", values="jumlah").fillna(0)
            pivot.plot(kind="bar", stacked=True, figsize=(8,6))
            # tampilkan visualisasi data
            plt.title("Jumlah Karyawan per Departemen Berdasarkan Gender")
            plt.ylabel("Jumlah Karyawan")
            plt.xticks(rotation=45)
            plt.show()

        elif choice == "5":
            col = input("Masukkan nama kolom kategorikal (contoh: gender, jabatan, nama_departemen): ")
            df = query_to_df(conn, f"SELECT {col} FROM karyawan")
            counts = df[col].value_counts()
            # tampilkan visualisasi data
            plt.figure(figsize=(6,6))
            plt.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=140)
            centre_circle = plt.Circle((0,0),0.70,fc='white')
            fig = plt.gcf()
            fig.gca().add_artist(centre_circle)
            plt.title(f"Proporsi Karyawan berdasarkan {col}")
            plt.show()

        elif choice == "6":
            # Pilihan kolom numerik yang umum ada di DB
            numeric_cols = ['usia', 'gaji', 'pengalaman_bekerja', 'skor_performance']
            print("Pilih kolom numerik untuk histogram:")
            for i, c in enumerate(numeric_cols, start=1):
                print(f"{i}. {c}")
            print(f"{len(numeric_cols)+1}. Masukkan nama kolom lain")

            sel = input(f"Pilih (1-{len(numeric_cols)+1}): ").strip()
            try:
                sel_i = int(sel)
                if 1 <= sel_i <= len(numeric_cols):
                    col = numeric_cols[sel_i-1]
                elif sel_i == len(numeric_cols)+1:
                    col = input("Masukkan nama kolom numerik: ").strip()
                else:
                    print("Pilihan tidak valid.")
                    continue
            except ValueError:
                print("Input tidak valid.")
                continue

            # Ambil data kolom tersebut dari DB
            try:
                df = query_to_df(conn, f"SELECT `{col}` FROM karyawan WHERE `{col}` IS NOT NULL;")
            except Exception as e:
                print(f"[ERROR] Gagal mengambil kolom {col}: {e}")
                continue

            if col not in df.columns or df.empty:
                print("Tidak ada data untuk kolom ini atau kolom tidak ditemukan.")
                continue

            # Pastikan numerik dan bersihkan data missing
            series = pd.to_numeric(df[col], errors='coerce').dropna()
            if series.empty:
                print("Tidak ada nilai numerik yang valid untuk kolom ini.")
                continue

            plt.figure(figsize=(8,6))
            sns.histplot(series, kde=True)
            plt.title(f"Histogram dan KDE untuk '{col}'")
            plt.xlabel(col)
            plt.ylabel("Frekuensi")
            plt.tight_layout()

            try:
                plt.show()
            except Exception:
                print("[INFO] Tidak dapat menampilkan plot. File PNG sudah disimpan.")
            plt.close()

        elif choice == "0":
            break
        else:
            print("Pilihan tidak valid, coba lagi.")


# -------------------------
# LOOP UNTUK MAIN MENU
# -------------------------
def show_menu():
    print("\n==============================================")
    print("SELAMAT DATANG DI DATABASE KARYAWAN SUPERCORP! ")
    print("==============================================")
    print("=== MENU UTAMA ===")
    print("1. Tampilkan Data Karyawan")
    print("2. Tampilkan Statistik Data Karyawan")
    print("3. Tampilkan Visualisasi Data (Bar Chart)")
    print("4. Tambah Data Karyawan Baru")
    print("5. Edit Data Karyawan")
    print("6. Delete Data Karyawan")
    print("7. Filter Data Berdasarkan Kategori")
    print("8. Sort dan Show Data Karyawan")
    print("9. Export Data ke CSV/Excel")
    print("10. Simulasi Kenaikan Gaji Karyawan")
    print("11. Top Ranking Data Karyawan")
    print("12. Tampilkan Visualisasi Data (PLUS++)")
    print("13. Generate Laporan Dashboard Karyawan")
    print("14. Keluar Dari Program")

def main():
    # Meminta user untuk input credentials untuk SQL nya
    print("Silakan masukkan kredensial MySQL Anda.")
    host = input("Host (default: localhost): ").strip() or "localhost"
    user = input("User (default: root): ").strip() or "root"
    password = input("Password: ")

    # Menghubungkan koneksi ke server SQL
    try:
        server_conn = get_server_connection(host, user, password)
    except mysql.connector.Error as err:
        print(f"[ERROR] Gagal terhubung ke server MySQL: {err}")
        return

    # Cek apakah database sudah ada atau belum
    db_name = "supercorp_database"
    try:
        cursor = server_conn.cursor()
        cursor.execute("SHOW DATABASES LIKE %s;", (db_name,))
        db_exists = cursor.fetchone() is not None
        cursor.close()
    except Exception as e:
        print(f"[ERROR] Gagal memeriksa database: {e}")
        server_conn.close()

    if not db_exists:
        print(f"Database '{db_name}' tidak ditemukan pada server.")
        choice = input("Apakah Anda ingin mengimpor file SQL untuk membuat database sekarang? (y/n): ").strip().lower()
        if choice == 'y':
            ok = execute_sql_file_on_server(SQL_FILENAME, server_conn)
            if not ok:
                print("[ERROR] Gagal mengimpor SQL. Periksa file dan coba lagi.")
                server_conn.close()
                return
        else:
            print("Keluar. Silakan impor database secara manual lalu jalankan ulang aplikasi.")
            server_conn.close()
            return

    # Menghubungkan ke database
    try:
        db_conn = get_db_connection(host, user, password, db_name)
    except mysql.connector.Error as err:
        print(f"[ERROR] Gagal koneksi ke database {db_name}: {err}")
        server_conn.close()
        return

    # Loop Menu Utama
    try:
        while True:
            show_menu()
            pilih = input("Masukkan Pilihan Anda (1-14): ").strip()
            if pilih == '1': 
                tampilkan_data(db_conn)
            elif pilih == '2':
                hitung_statistik(db_conn)
            elif pilih == '3':
                tampilkan_visualisasi(db_conn)
            elif pilih == '4':
                tambah_data(db_conn)
            elif pilih == '5':
                edit_data(db_conn)
            elif pilih == '6':
                delete_data(db_conn)
            elif pilih == '7':
                filter_data(db_conn)
            elif pilih == '8':
                sorting_data(db_conn)
            elif pilih == '9':
                export_data(db_conn)
            elif pilih == '10':
                simulasi_gaji(db_conn)
            elif pilih == '11':
                ranking_topn(db_conn)
            elif pilih == '12':
                visualisasi_data2(db_conn)
            elif pilih == '13':
                laporan_dashboard(db_conn)
            elif pilih == '14':
                print("Terima kasih! Sampai jumpa.")
                break
            else:
                print("Pilihan tidak valid. Masukkan angka 1-14.")
    finally:
        try:
            db_conn.close()
            server_conn.close()
        except Exception:
            pass

if __name__ == "__main__":
    main()
