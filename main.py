# COMO VAI SER O SITE
# simulaçõ de chatgpt
# a cada mensagem enviada:
# mostra a mensagem do usuario
# envia pra ia
# ia responde, simoples

#usaremos streamlit, comum pra site que usa ia
# o bichao é tao brabo que faz back/front end no mesmo file
import streamlit as st
from openai import OpenAI

modelo = OpenAI(api_key="SUA CHAVE AQUI")

st.write('# chat bot com bichão respondedor (ia)')

if not 'lista_mensagens' in st.session_state:
    st.session_state['lista_mensagens'] = [] #inicia a lista de mensagens

# mostra todas as mensagens anteriores
for mensagem in st.session_state['lista_mensagens']:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

mensagem_user = st.chat_input('Manda aí que o bichão respondedor responderá')

if mensagem_user:
    st.chat_message("user").write(mensagem_user)
    mensagem = {"role": "user", "content": mensagem_user}
    st.session_state['lista_mensagens'].append(mensagem)

    resposta_modelo = modelo.chat.completions.create(
        messages=st.session_state['lista_mensagens'],
        model="gpt-4o" # escolhendo o modelo da ia, pq vem como lista com um unico indice
    )
    resposta_ia = resposta_modelo.choices[0].message.content

    st.chat_message("assistant").write(resposta_ia)
    mensagem_ia = {"role": "assistant", "content": resposta_ia}
    st.session_state['lista_mensagens'].append(mensagem_ia)

# na programção, os termos se referem:
# user = o humano (ou o cachorro dele)
# assistant = a ia (o bichão respondedor, ou o cachorro dele)

# agora, precisamos criar a 'memoria' da ia
# ou seja, a mensagem antiga não sumir ao enviar outra
