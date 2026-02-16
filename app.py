import streamlit as st
import google.generativeai as genai

# --- Configuração da Página ---
st.set_page_config(page_title="Assistente da Equipa", layout="centered")
st.title("🚀 Nosso Assistente de IA")
st.subheader("Ferramenta interna para a equipa")

# --- Configuração da API ---
# No Streamlit Cloud, configuramos a KEY nos 'Secrets' para segurança
if "GOOGLE_API_KEY" in st.secrets:
    api_key = st.secrets["GOOGLE_API_KEY"]
else:
    api_key = st.sidebar.text_input("Insere a tua API Key do Google:", type="password")

if api_key:
    genai.configure(api_key=api_key)
    
    # Configuração do modelo (ajusta conforme o teu projeto no AI Studio)
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config={
            "temperature": 0.7,
            "top_p": 0.95,
            "max_output_tokens": 2048,
        }
    )

    # --- Interface do Chat ---
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Mostrar histórico de mensagens
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Input do utilizador
    if prompt := st.chat_input("Como posso ajudar a equipa hoje?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Resposta da IA
        with st.chat_message("assistant"):
            try:
                response = model.generate_content(prompt)
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "content": response.text})
            except Exception as e:
                st.error(f"Erro ao ligar à API: {e}")
else:
    st.warning("Por favor, configura a tua API Key para começar.")
