# 🕵️ PromoHunter

**PromoHunter** é um assistente inteligente de busca de ofertas que utiliza Agentes de IA autônomos para encontrar, analisar e selecionar os melhores preços de produtos na internet em tempo real.

O projeto demonstra a orquestração de agentes com **CrewAI**, interface amigável com **Streamlit** e automação de desktop com **PyAutoGUI**.

---

## 🚀 Tecnologias Utilizadas

* **[Python 3.13+](https://www.python.org/)**: Linguagem base.
* **[Streamlit](https://streamlit.io/)**: Interface Web interativa para interação com o usuário.
* **[CrewAI](https://crewai.com/)**: Framework para orquestração de agentes de IA.
* **[Google Gemini](https://ai.google.dev/)**: LLM (Large Language Model) gratuito utilizado como "cérebro" dos agentes.
* **[Serper.dev](https://serper.dev/)**: API de busca do Google para dados em tempo real.
* **[PyAutoGUI](https://pyautogui.readthedocs.io/)**: Biblioteca para automação de mouse e teclado (RPA).

---

## ⚙️ Pré-requisitos

Para rodar este projeto, você precisará das seguintes chaves de API (são gratuitas para uso limitado/estudantes):

1.  **Google AI Studio Key:** Para usar o modelo Gemini.
2.  **Serper API Key:** Para realizar buscas no Google Shopping.

---

## 📦 Instalação e Configuração

### 1. Clone o repositório
```bash
git clone [https://github.com/SEU_USUARIO/PromoHunter.git](https://github.com/SEU_USUARIO/PromoHunter.git)
cd PromoHunter
````

### 2. Crie um ambiente virtual (Opcional, mas recomendado)
```bash
python -m venv venv
# No Windows:
venv\Scripts\activate
# No Linux/Mac:
source venv/bin/activate
````

### 3. Instale as dependências
```bash
pip install -r requirements.txt
````

### 4. Configuração de Variáveis de Ambiente
```bash
GOOGLE_API_KEY=Cole_Sua_Chave_Do_Google_Aqui
SERPER_API_KEY=Cole_Sua_Chave_Do_Serper_Aqui
````

---

## ▶️ Como Rodar
Execute o comando abaixo no terminal:
```bash
streamlit run app.py
````
O navegador abrirá automaticamente no endereço http://localhost:8501.

---

## 🖥️ Funcionalidades

* 🔍 Busca Inteligente: Digite o nome de um produto (ex: "Samsung S23") e receba resultados em tempo real.
* 🤖 Agentes Autônomos:
  
  - 🕵️ Pesquisador: Varre a web em busca de preços, lojas e oportunidades.
  - 📊 Analista: Compara todas as opções e escolhe o melhor custo-benefício.
    
* ⚙️ Automação (RPA):
  
  - 🖱️ Botão dedicado que usa PyAutoGUI para abrir automaticamente o navegador no seu computador e direcionar você para a compra.
  - 💻 Demonstração prática de automação e controle de SO.

---

## ⚠️ Observação para Windows
Este projeto contém um patch de compatibilidade no app.py para lidar com sinais de sistema (SIGHUP, SIGTSTP) que o CrewAI utiliza, garantindo funcionamento estável em ambientes Windows.

---

## 📝 Autor
**Gabriel Purificate**
