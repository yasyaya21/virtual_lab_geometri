# virtualimport streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# --- Konfigurasi Halaman ---
st.set_page_config(layout="wide", page_title="🔬 Virtual Lab Transformasi Geometri")
st.title("🔬 Virtual Lab Transformasi Geometri")
st.markdown("Interaktif untuk **Rotasi**, **Dilatasi**, **Refleksi**, dan **Translasi**.")

# --- Fungsi Dasar (Objek) ---
def create_polygon(vertices):
    """Membuat poligon dasar dari list koordinat (misal: segitiga)"""
    # Menutup poligon dengan mengulang titik pertama
    polygon = np.array(vertices + [vertices[0]])
    return polygon.T # Transpose agar formatnya (2, N)

# --- Fungsi Visualisasi ---
def plot_transformation(original_points, transformed_points, title):
    """Membuat plot untuk visualisasi transformasi"""
    fig, ax = plt.subplots(figsize=(8, 8))

    # Plot Asli
    ax.plot(original_points[0], original_points[1], 'b-', marker='o', label='Asli (P)')
    ax.fill(original_points[0], original_points[1], 'lightblue', alpha=0.5)

    # Plot Hasil Transformasi
    ax.plot(transformed_points[0], transformed_points[1], 'r--', marker='x', label='Transformasi (P\')')
    ax.fill(transformed_points[0], transformed_points[1], 'salmon', alpha=0.5)

    # Pengaturan Plot
    all_points = np.hstack((original_points, transformed_points))
    # Mengambil rentang maksimum dari semua koordinat
    if all_points.size > 0:
        max_abs = np.max(np.abs(all_points))
        max_range = max(max_abs * 1.5, 5) # Minimum range 5
    else:
        max_range = 5 # Default
    
    ax.set_xlim(-max_range, max_range)
    ax.set_ylim(-max_range, max_range)
    
    # Menandai sumbu X dan Y
    ax.axhline(0, color='black', linewidth=1.0)
    ax.axvline(0, color='black', linewidth=1.0)
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.set_aspect('equal', adjustable='box')
    ax.set_title(title, fontsize=14)
    ax.legend(loc='lower right')
    ax.set_xlabel("Sumbu X")
    ax.set_ylabel("Sumbu Y")
    
    return fig

# --- Sidebar untuk Input Objek Awal ---
st.sidebar.header("📐 Objek Awal (Segitiga PQR)")

# Membiarkan user mengubah titik awal 
st.sidebar.markdown("Masukkan **Koordinat Titik Sudut (x, y)**:")
x1 = st.sidebar.number_input("x P", value=1, key="x1_in")
y1 = st.sidebar.number_input("y P", value=1, key="y1_in")
x2 = st.sidebar.number_input("x Q", value=3, key="x2_in")
y2 = st.sidebar.number_input("y Q", value=4, key="y2_in")
x3 = st.sidebar.number_input("x R", value=5, key="x3_in")
y3 = st.sidebar.number_input("y R", value=1, key="y3_in")

current_vertices = [[x1, y1], [x2, y2], [x3, y3]]
initial_polygon_T = create_polygon(current_vertices)

# --- Konten Utama (Tab) ---
tab1, tab2, tab3, tab4 = st.tabs(["➡️ Translasi", "🔄 Rotasi", "🔍 Dilatasi", "↔️ Refleksi"])

# ----------------------------------------------------
# --- TAB 1: TRANSLASI (Pergeseran) ---
# ----------------------------------------------------
with tab1:
    st.header("➡️ Translasi (Pergeseran)")
    st.markdown("Geser slider untuk mengubah vektor translasi **T(tx, ty)**.")
    col_vis, col_param = st.columns([2, 1])

    with col_param:
        st.subheader("Parameter Translasi")
        tx = st.slider("Komponen x (tx)", -5.0, 5.0, 2.0, key='tx_t1')
        ty = st.slider("Komponen y (ty)", -5.0, 5.0, 1.0, key='ty_t1')
        st.info(f"Vektor Translasi **T = ({tx}, {ty})**")
        
        # Rumus Matematis
        st.subheader("Rumus")
        st.latex(r"P'(x', y') = P(x, y) + T(t_x, t_y)")

    # Transformasi Translasi
    translation_vector = np.array([[tx], [ty]])
    T = np.tile(translation_vector, (1, initial_polygon_T.shape[1]))
    transformed_T = initial_polygon_T + T

    with col_vis:
        st.subheader("Visualisasi")
        fig_t = plot_transformation(initial_polygon_T, transformed_T, "Hasil Translasi")
        st.pyplot(fig_t)

# ----------------------------------------------------
# --- TAB 2: ROTASI (Perputaran) ---
# ----------------------------------------------------
with tab2:
    st.header("🔄 Rotasi (Perputaran)")
    st.markdown("Putar slider untuk mengubah sudut rotasi $\\theta$ dengan pusat rotasi di **O(0, 0)**.")
    col_vis, col_param = st.columns([2, 1])

    with col_param:
        st.subheader("Parameter Rotasi")
        angle_deg = st.slider("Sudut Rotasi (derajat)", -180, 180, 45, key='angle_r2')
        st.info(f"Sudut **$\\theta$ = {angle_deg}°**")
        
        # Rumus Matematis
        st.subheader("Rumus")
        st.latex(r"""
            \begin{pmatrix} x' \\ y' \end{pmatrix} =
            \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}
            \begin{pmatrix} x \\ y \end{pmatrix}
        """)

    # Transformasi Rotasi
    angle_rad = np.deg2rad(angle_deg)
    R = np.array([
        [np.cos(angle_rad), -np.sin(angle_rad)],
        [np.sin(angle_rad), np.cos(angle_rad)]
    ])
    transformed_R = R @ initial_polygon_T 

    with col_vis:
        st.subheader("Visualisasi")
        fig_r = plot_transformation(initial_polygon_T, transformed_R, f"Hasil Rotasi {angle_deg}° (Pusat O(0,0))")
        st.pyplot(fig_r)

# ----------------------------------------------------
# --- TAB 3: DILATASI (Penskalaan) ---
# ----------------------------------------------------
with tab3:
    st.header("🔍 Dilatasi (Penskalaan)")
    st.markdown("Ubah slider untuk mengatur faktor skala **k** dengan pusat dilatasi di **O(0, 0)**.")
    col_vis, col_param = st.columns([2, 1])

    with col_param:
        st.subheader("Parameter Dilatasi")
        k_factor = st.slider("Faktor Skala (k)", 0.1, 3.0, 1.5, 0.1, key='k_d3')
        st.info(f"Faktor Skala **k = {k_factor}**")
        
        # Rumus Matematis
        st.subheader("Rumus")
        st.latex(r"""
            \begin{pmatrix} x' \\ y' \end{pmatrix} =
            \begin{pmatrix} k & 0 \\ 0 & k \end{pmatrix}
            \begin{pmatrix} x \\ y \end{pmatrix}
        """)

    # Transformasi Dilatasi
    D = np.array([
        [k_factor, 0],
        [0, k_factor]
    ])
    transformed_D = D @ initial_polygon_T

    with col_vis:
        st.subheader("Visualisasi")
        fig_d = plot_transformation(initial_polygon_T, transformed_D, f"Hasil Dilatasi dengan k={k_factor} (Pusat O(0,0))")
        st.pyplot(fig_d)

# ----------------------------------------------------
# --- TAB 4: REFLEKSI (Pencerminan) ---
# ----------------------------------------------------
with tab4:
    st.header("↔️ Refleksi (Pencerminan)")
    st.markdown("Pilih sumbu refleksi untuk melihat hasil pencerminan objek.")
    col_vis, col_param = st.columns([2, 1])

    with col_param:
        st.subheader("Pilih Sumbu Pencerminan")
        reflection_axis = st.radio("Sumbu Refleksi",
                                   ['Sumbu X (y=0)', 'Sumbu Y (x=0)', 'Garis y=x', 'Garis y=-x'], key='axis_f4')

        # Transformasi Refleksi dan Rumus
        M = np.identity(2)
        matrix_latex = ""

        if reflection_axis == 'Sumbu X (y=0)':
            M = np.array([[1, 0], [0, -1]])
            matrix_latex = r"""\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}"""
            st.info("Pencerminan terhadap sumbu X: $P'(x, -y)$")
        elif reflection_axis == 'Sumbu Y (x=0)':
            M = np.array([[-1, 0], [0, 1]])
            matrix_latex = r"""\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}"""
            st.info("Pencerminan terhadap sumbu Y: $P'(-x, y)$")
        elif reflection_axis == 'Garis y=x':
            M = np.array([[0, 1], [1, 0]])
            matrix_latex = r"""\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}"""
            st.info("Pencerminan terhadap garis y=x: $P'(y, x)$")
        elif reflection_axis == 'Garis y=-x':
            M = np.array([[0, -1], [-1, 0]])
            matrix_latex = r"""\begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}"""
            st.info("Pencerminan terhadap garis y=-x: $P'(-y, -x)$")

        st.subheader("Rumus Matriks")
        st.latex(r"""
            \begin{pmatrix} x' \\ y' \end{pmatrix} =
            """ + matrix_latex +
            r"""
            \begin{pmatrix} x \\ y \end{pmatrix}
        """)

    transformed_F = M @ initial_polygon_T

    with col_vis:
        st.subheader("Visualisasi")
        fig_f = plot_transformation(initial_polygon_T, transformed_F, f"Hasil Refleksi terhadap {reflection_axis}")
        st.pyplot(fig_f)_lab_geometri
