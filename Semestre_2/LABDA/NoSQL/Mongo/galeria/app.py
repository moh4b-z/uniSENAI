import io
import gridfs
import streamlit as st
from PIL import Image
from pymongo import MongoClient

st.set_page_config(page_title="Galerias de Faces", layout="wide")

@st.cache_resource
def conectar():
    db = MongoClient(st.secrets["MONGO_URI"])["faces_db"]
    return db, gridfs.GridFS(db)

db, fs = conectar()
st.title("Galerias de Faces")

# Métricas logo abaixo do título
total_banco = db.fs.files.count_documents({})
pessoas = db.fs.files.distinct("metadata.pessoa")
m1, m2 = st.columns(2)
m1.metric("Imagens no banco", total_banco)
m2.metric("Pessoas diferentes", len(pessoas))

# 1. Filtros
c1, c2 = st.columns(2)
expr = c1.selectbox("Expressão", ["todas", "neutra", "sorrindo"])
pessoa = c2.number_input("Número da pessoa (0 = todas)", min_value=0, step=1)
filtro = {}
if expr != "todas":
    filtro["metadata.expressao"] = expr
if pessoa:
    filtro["metadata.pessoa"] = int(pessoa)

# 2. Paginação e grade: 5 colunas, 15 imagens por página
por_pagina = 15
total = db.fs.files.count_documents(filtro)
paginas = max(1, (total + por_pagina - 1) // por_pagina)
pagina = st.number_input(f"Página (1 a {paginas})", min_value=1, max_value=paginas, value=1)
st.caption(f"{total} imagens encontradas")

arquivos = (db.fs.files.find(filtro).sort("metadata.pessoa", 1)
            .skip((pagina - 1) * por_pagina).limit(por_pagina))
colunas = st.columns(5)
for i, info in enumerate(arquivos):
    img = Image.open(io.BytesIO(fs.get(info["_id"]).read()))
    meta = info.get("metadata", {})
    legenda = f"Pessoa {meta.get('pessoa', '?')} · {meta.get('expressao', '?')}"
    colunas[i % 5].image(img, caption=legenda)

# 3. Upload
st.divider()
st.subheader("Enviar nova foto")
with st.form("upload", clear_on_submit=True):
    arquivo = st.file_uploader("Imagem JPG", type=["jpg", "jpeg"])
    num = st.number_input("Número da pessoa", min_value=1, step=1)
    nova_expr = st.selectbox("Expressão da foto", ["neutra", "sorrindo"])
    if st.form_submit_button("Enviar") and arquivo:
        if fs.exists(filename=arquivo.name):
            st.warning(f"Já existe uma imagem chamada {arquivo.name}.")
        else:
            dados = arquivo.getvalue()
            largura, altura = Image.open(io.BytesIO(dados)).size
            fs.put(dados, filename=arquivo.name, metadata={
                "pessoa": int(num), "expressao": nova_expr,
                "largura": largura, "altura": altura, "origem": "upload"})
            st.success(f"{arquivo.name} enviada!")
