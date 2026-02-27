import json
import os
from typing import List

def list_creators(json_path: str = "transcricoes.json") -> List[str]:
    """
    Lê o arquivo JSON e retorna uma lista com todos os creators únicos disponíveis.
    
    Args:
        json_path (str): Caminho para o arquivo JSON contendo as transcrições.
        
    Returns:
        List[str]: Lista de creators únicos.
    """
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"Arquivo '{json_path}' não encontrado.")
        
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            transcricoes = json.load(f)
    except json.JSONDecodeError:
        raise ValueError(f"Não foi possível ler o arquivo JSON '{json_path}'.")
    
    creators = {
        t.get("creator")
        for t in transcricoes
        if t.get("creator")
    }
    
    return sorted(creators)


def get_creator_transcripts(creator: str, json_path: str = "transcricoes.json") -> str:
    """
    Lê as transcrições do arquivo JSON e retorna todas as transcrições 
    de um criador específico em uma única string formatada em Markdown.
    
    Args:
        creator (str): O nome do criador para filtrar as transcrições.
        json_path (str): Caminho para o arquivo JSON contendo as transcrições.
        
    Returns:
        str: String contendo as transcrições no formato especificado.
    """
    if not os.path.exists(json_path):
        return f"Erro: Arquivo '{json_path}' não encontrado."
        
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            transcricoes = json.load(f)
    except json.JSONDecodeError:
        return f"Erro: Não foi possível ler o arquivo JSON '{json_path}'."
        
    transcricoes_creator = [
        t for t in transcricoes
        if t.get("creator") == creator
    ]
    
    if not transcricoes_creator:
        return f"Nenhuma transcrição encontrada para o creator: {creator}"
        
    resultado = []
    for i, item in enumerate(transcricoes_creator, start=1):
        texto = item.get("transcription", "").strip()
        resultado.append(f"Transcript {i}\n{texto}")
        
    return "\n\n".join(resultado)

