
import streamlit as st

# إعداد الصفحة
st.set_page_config(
    page_title="نظام حجز المطاعم",
    page_icon="🍽️",
    layout="wide"
)

# تصميم الواجهة
st.markdown("""
<style>
.stApp {
    direction: rtl;
    text-align: right;
}
h1, h2, h3, p, label {
    text-align: right;
}
</style>
""", unsafe_allow_html=True)

# تهيئة البيانات
if "tables" not in st.session_state:
    st.session_state.tables = {
        1: True,
        2: True,
        3: True,
        4: True,
        5: True
    }

if "reservations" not in st.session_state:
    st.session_state.reservations = []

tables = st.session_state.tables
reservations = st.session_state.reservations

# القائمة الجانبية
st.sidebar.title("🍽️ نظام المطعم")

page = st.sidebar.radio(
    "القائمة الرئيسية",
    [
        "🏠 الرئيسية",
        "🪑 الطاولات",
        "📝 حجز طاولة",
        "📋 الحجوزات",
        "❌ إلغاء حجز"
    ]
)

# الصفحة الرئيسية
if page == "🏠 الرئيسية":

    st.title("🍽️ مرحباً بك في نظام حجز المطاعم")
    st.write("يمكنك إدارة الطاولات والحجوزات بسهولة.")

    available = sum(tables.values())
    booked = len(tables) - available

    col1, col2, col3 = st.columns(3)

    col1.metric("إجمالي الطاولات", len(tables))
    col2.metric("الطاولات المتاحة", available)
    col3.metric("الطاولات المحجوزة", booked)

    st.divider()

    st.subheader("حالة المطعم")

    for table_num, is_available in tables.items():
        if is_available:
            st.success(f"🟢 الطاولة {table_num} - متاحة")
        else:
            st.error(f"🔴 الطاولة {table_num} - محجوزة")


# صفحة الطاولات
elif page == "🪑 الطاولات":

    st.title("🪑 حالة الطاولات")
    st.write("تعرف على حالة جميع طاولات المطعم.")

    cols = st.columns(3)

    for i, (table_num, is_available) in enumerate(tables.items()):
        with cols[i % 3]:
            if is_available:
                st.success(f"🟢 الطاولة {table_num}\n\nمتاحة")
            else:
                st.error(f"🔴 الطاولة {table_num}\n\nمحجوزة")


# صفحة حجز طاولة
elif page == "📝 حجز طاولة":

    st.title("📝 حجز طاولة جديدة")

    available_tables = [
        num for num, status in tables.items() if status
    ]

    if not available_tables:
        st.warning("عذراً، جميع الطاولات محجوزة حالياً!")

    else:
        with st.form("reservation_form"):

            name = st.text_input("اسم العميل")

            guests = st.number_input(
                "عدد الضيوف",
                min_value=1,
                max_value=20,
                step=1
            )

            table_choice = st.selectbox(
                "اختر رقم الطاولة",
                available_tables
            )

            submitted = st.form_submit_button(
                "تأكيد الحجز",
                use_container_width=True
            )

            if submitted:

                if not name.strip():
                    st.warning("يرجى إدخال اسم العميل.")

                else:
                    tables[table_choice] = False

                    reservation = {
                        "name": name.strip(),
                        "guests": guests,
                        "table": table_choice
                    }

                    reservations.append(reservation)

                    st.success(
                        f"تم الحجز بنجاح! الطاولة {table_choice} "
                        f"باسم {name} لعدد {guests} ضيوف."
                    )


# صفحة عرض الحجوزات
elif page == "📋 الحجوزات":

    st.title("📋 جميع الحجوزات")

    if len(reservations) == 0:
        st.info("لا توجد حجوزات حتى الآن.")

    else:
        for index, res in enumerate(reservations, start=1):

            with st.container(border=True):
                st.subheader(f"الحجز رقم {index}")
                st.write(f"👤 اسم العميل: {res['name']}")
                st.write(f"👥 عدد الضيوف: {res['guests']}")
                st.write(f"🪑 رقم الطاولة: {res['table']}")


# صفحة إلغاء الحجز
elif page == "❌ إلغاء حجز":

    st.title("❌ إلغاء حجز")

    if len(reservations) == 0:
        st.info("لا توجد حجوزات لإلغائها.")

    else:

        reservation_options = [
            f"{i + 1} - {res['name']} (الطاولة {res['table']})"
            for i, res in enumerate(reservations)
        ]

        selected = st.selectbox(
            "اختر الحجز الذي تريد إلغاءه",
            range(len(reservations)),
            format_func=lambda i: reservation_options[i]
        )

        if st.button("تأكيد إلغاء الحجز", use_container_width=True):

            removed_res = reservations.pop(selected)

            table_to_free = removed_res["table"]

            tables[table_to_free] = True

            st.success(
                f"تم إلغاء حجز {removed_res['name']} "
                f"وإعادة الطاولة {table_to_free} إلى قائمة الطاولات المتاحة."
            )
