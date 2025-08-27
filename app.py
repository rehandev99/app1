import streamlit as st
import math

st.title("Web Tugas")

menu = st.selectbox(
    "Pilih fitur yang ingin Anda gunakan:",
    ("Kalkulator", "Konversi Suhu", "Baris Fibonacci")
)

st.markdown("---")

if menu == "Kalkulator":
    st.header("Kalkulator")

    col1, col2, col3 = st.columns(3)

    with col1:
        angka1 = st.number_input("Masukkan angka pertama", step=1.0)

    with col2:
        operator = st.selectbox("Pilih operator", ('+', '-', '*', '/'))

    with col3:
        angka2 = st.number_input("Masukkan angka kedua", step=1.0)

    hasil_kalkulator = None
    
    if st.button("Hitung"):
        if operator == '+':
            hasil_kalkulator = angka1 + angka2
        elif operator == '-':
            hasil_kalkulator = angka1 - angka2
        elif operator == '*':
            hasil_kalkulator = angka1 * angka2
        elif operator == '/':
            if angka2 != 0:
                hasil_kalkulator = angka1 / angka2
            else:
                st.error("Error: Pembagian dengan nol tidak diizinkan!")

    if hasil_kalkulator is not None:
        st.success(f"Hasilnya: {hasil_kalkulator}")

elif menu == "Konversi Suhu":
    st.header("Konversi Suhu")

    def convert_temp(value, from_unit, to_unit):
        if from_unit == 'Celcius':
            if to_unit == 'Celcius': return value
            if to_unit == 'Reamur': return value * 0.8
            if to_unit == 'Fahrenheit': return (value * 9/5) + 32
        elif from_unit == 'Reamur':
            if to_unit == 'Celcius': return value * 5/4
            if to_unit == 'Reamur': return value
            if to_unit == 'Fahrenheit': return (value * 9/4) + 32
        elif from_unit == 'Fahrenheit':
            if to_unit == 'Celcius': return (value - 32) * 5/9
            if to_unit == 'Reamur': return (value - 32) * 4/9
            if to_unit == 'Fahrenheit': return value
        return None

    col_temp1, col_temp2, col_temp3 = st.columns(3)

    with col_temp1:
        suhu = st.number_input("Masukkan nilai suhu", step=1.0)
    with col_temp2:
        satuan_dari = st.selectbox("Dari", ('Celcius', 'Reamur', 'Fahrenheit'))
    with col_temp3:
        satuan_ke = st.selectbox("Ke", ('Celcius', 'Reamur', 'Fahrenheit'))

    if st.button("Konversi"):
        hasil_konversi = convert_temp(suhu, satuan_dari, satuan_ke)
        if hasil_konversi is not None:
            st.success(f"Hasil konversi: {hasil_konversi:.2f} {satuan_ke}")

elif menu == "Baris Fibonacci":
    st.header("Baris Fibonacci")

    n = st.number_input("Masukkan jumlah deret (n)", min_value=1, step=1)

    if st.button("Tampilkan Deret"):
        deret = [0, 1]
        if n > 2:
            while len(deret) < n:
                deret.append(deret[-1] + deret[-2])
        
        if n == 1:
            st.write("Deret Fibonacci hingga 1 nilai:", deret[0])
        elif n > 1:
            st.write("Deret Fibonacci hingga", n, "nilai:")
            st.write(deret[:n])
