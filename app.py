import sys
import signal
import os
import time

# --- Adaptação para rodar em Windows ---
if sys.platform.startswith('win'):
    def handler(signum, frame):
        pass

    unix_signals = ['SIGHUP', 'SIGCONT', 'SIGTSTP', 'SIGQUIT', 'SIGUSR1', 'SIGUSR2', 'SIGTERM']
    
    for sig_name in unix_signals:
        if not hasattr(signal, sig_name):
            setattr(signal, sig_name, 1) 

    try:
        if hasattr(signal, 'SIGTERM'):
            signal.signal(signal.SIGTERM, handler)
    except Exception:
        pass

import streamlit as st
import pyautogui
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm_gemini = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    verbose=True,
    temperature=0.5,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

st.set_page_config(page_title="Caçador de Promoções", layout="wide")
st.title("🕵️ Agente de Promoções (CrewAI + Gemini + PyAutoGUI)")

search_tool = SerperDevTool()

def rodar_agentes(produto):
    # Agente 1
    pesquisador = Agent(
        role='Pesquisador de Ofertas',
        goal=f'Pesquisar preço do {produto} no Brasil.',
        backstory='Especialista em encontrar preços no Google Shopping.',
        tools=[search_tool],
        llm=llm_gemini,
        verbose=True,
        allow_delegation=False
    )

    # Agente 2
    analista = Agent(
        role='Analista de Custos',
        goal='Selecionar a melhor oferta.',
        backstory='Analisa os dados e escolhe o melhor custo-benefício.',
        llm=llm_gemini,
        verbose=True,
        allow_delegation=False
    )

    # Tarefas
    tarefa_pesquisa = Task(
        description=f'Busque no Google Shopping: "comprar {produto} preço". Traga 3 opções.',
        agent=pesquisador,
        expected_output="Lista com Loja, Preço e Link."
    )

    tarefa_analise = Task(
        description='Diga qual é a melhor oferta e forneça o link.',
        agent=analista,
        expected_output="Resumo final: Melhor Loja | Preço | Link"
    )

    crew = Crew(
        agents=[pesquisador, analista],
        tasks=[tarefa_pesquisa, tarefa_analise],
        verbose=True,
        process=Process.sequential
    )

    return crew.kickoff()

# --- Layout ---
produto_desejado = st.text_input("Nome do Produto:", "Samsung Galaxy S23")

col1, col2 = st.columns(2)

with col1:
    if st.button("🚀 Iniciar Agentes"):
        if not produto_desejado:
            st.warning("Digite um produto.")
        elif not os.getenv("GOOGLE_API_KEY"):
            st.error("Erro: GOOGLE_API_KEY não encontrada no .env")
        else:
            with st.spinner("Os agentes estão trabalhando..."):
                try:
                    resultado = rodar_agentes(produto_desejado)
                    st.success("Concluído!")
                    st.markdown(f"### Resultado:\n{resultado}")
                except Exception as e:
                    st.error(f"Erro ao executar: {e}")

with col2:
    st.write("### 🤖 Automação (PyAutoGUI)")
    st.info("Ao clicar, solte o mouse por 2 segundos.")
    if st.button("Abrir Google com o Produto"):
        try:
            pyautogui.hotkey('ctrl', 't')
            time.sleep(0.5)
            pyautogui.write(f"comprar {produto_desejado}")
            pyautogui.press('enter')
            st.toast("Automação executada!", icon="✅")
        except Exception as e:
            st.error(f"Erro no PyAutoGUI: {e}")