from fastapi import Depends, HTTPException
from main import SECRET_KEY, ALGORITHM, oauth2_schema
from models import db
from sqlalchemy.orm import sessionmaker, Session
from models import Usuario
from jose import jwt, JWTError

def pegar_sessao():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally:
        session.close()

# Função criada para verificar o Token
def verificar_token(token: str = Depends(oauth2_schema), session: Session = Depends(pegar_sessao)):
    try:
        dic_info = jwt.decode(token, SECRET_KEY, ALGORITHM)
        id_usuario = int(dic_info.get("sub"))
    except JWTError: #as erro:
        #print(erro)
        raise HTTPException(status_code=401, detail="Acesso Negado, verifique a validade do token.")
    # verificar se o token é válido
    # extrair o ID do usuário do token
    usuario = session.query(Usuario).filter(Usuario.id==id_usuario).first()
    if not usuario: # Se o usuário não exixtir, seu acesso será inválido e aparecerá a mensagem "Acesso Inválido"
        raise HTTPException(status_code=401, detail="Acesso Inválido") # Pois o usuário está tentando acessar com um usuário que NÃO EXISTE
    return usuario