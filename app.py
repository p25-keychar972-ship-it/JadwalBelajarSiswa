import streamlit as st

# 1. Database User (Username: Password)
USERS = {
    "key": "key123",
    "acy": "acy123",
    "citra": "citra123",
    "aura": "aura123",
    "sipa": "sipa123"
}

# 2. Inisialisasi Session State (Agar data tidak hilang saat refresh)
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = ""
if 'jadwal' not in st.session_state:
    st.session_state.jadwal = {
        "Senin": ["Upacara", "MTK", "IPA"],
        "Selasa": ["IPS", "Agama", "B. Inggris"],
        "Rabu": ["IPS", "IPA", "Prakarya"],
        "Kamis": ["MTK", "B. Inggris", "Seni Budaya"],
        "Jumat": ["Penjas", "Agama", "Istirahat"]
    }

# --- FUNGSI LOGIN ---
def login_page():
    st.title("🔐 Login Jadwal Kelompok")
    user_input = st.text_input("Username")
    pass_input = st.text_input("Password", type="password")
    
    if st.button("Login"):
        if user_input in USERS and USERS[user_input] == pass_input:
            st.session_state.logged_in = True
            st.session_state.username = user_input
            st.rerun()
        else:
            st.error("Username atau Password salah!")

# --- HALAMAN UTAMA (Setelah Login) ---
def main_app():
    st.sidebar.write(f"👤 User: **{st.session_state.username}**")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("📅 Jadwal Belajar Kelompok")
    
    menu = st.sidebar.selectbox("Menu", ["Lihat Jadwal", "Tambah Pelajaran", "Hapus Jadwal"])

    if menu == "Lihat Jadwal":
        hari = st.selectbox("Pilih Hari", list(st.session_state.jadwal.keys()))
        st.subheader(f"Jadwal Hari {hari}")
        for mapel in st.session_state.jadwal[hari]:
            st.write(f"- {mapel}")

    elif menu == "Tambah Pelajaran":
        hari = st.selectbox("Pilih Hari", list(st.session_state.jadwal.keys()))
        mapel_baru = st.text_input("Masukkan Nama Mata Pelajaran")
        if st.button("Tambah"):
            st.session_state.jadwal[hari].append(mapel_baru)
            st.success(f"Berhasil ditambahkan ke hari {hari}!")

    elif menu == "Hapus Jadwal":
        hari = st.selectbox("Pilih Hari", list(st.session_state.jadwal.keys()))
        list_mapel = st.session_state.jadwal[hari]
        if list_mapel:
            pilihan_hapus = st.selectbox("Pilih pelajaran yang mau dihapus", list_mapel)
            if st.button("Hapus"):
                st.session_state.jadwal[hari].remove(pilihan_hapus)
                st.warning("Pelajaran telah dihapus!")
                st.rerun()
        else:
            st.info("Tidak ada jadwal di hari ini.")

# --- LOGIKA JALANNYA APLIKASI ---
if not st.session_state.logged_in:
    login_page()
else:
    main_app()