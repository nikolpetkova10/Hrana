import streamlit as st
import easyocr
from PIL import Image
import numpy as np

# Заглавие
st.title("🧪 Проверка за вредни съставки от снимка")

st.write("Качи снимка на етикет със съставки и приложението ще ги анализира.")

# Качване на файл
uploaded_file = st.file_uploader("Избери изображение", type=["jpg", "jpeg", "png"])

# Списък с вредни съставки (можеш да го разшириш)
harmful_ingredients = {
    "E621": "Мононатриев глутамат",
    "621": "Мононатриев глутамат",
    "E250": "Натриев нитрит",
    "E951": "Аспартам",
    "E102": "Тартразин"
}

if uploaded_file is not None:
    # Показване на изображението
    image = Image.open(uploaded_file)
    st.image(image, caption="Качена снимка", use_column_width=True)

    # OCR
    with st.spinner("Разчитане на текст..."):
        reader = easyocr.Reader(['en', 'bg'])
        img_array = np.array(image)
        results = reader.readtext(img_array, detail=0)

    extracted_text = " ".join(results)

    st.subheader("📄 Разпознат текст:")
    st.write(extracted_text)

    # Търсене на вредни съставки
    found = []

    for key, value in harmful_ingredients.items():
        if key.lower() in extracted_text.lower():
            found.append(f"{key} - {value}")

    st.subheader("⚠️ Открити потенциално вредни съставки:")

    if found:
        for item in found:
            st.error(item)
    else:
        st.success("Не са открити вредни съставки 🎉")
