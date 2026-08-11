# Manusacadas — Site Flask

Landing page responsiva para a Manusacadas, desenvolvida com Flask + HTML + CSS + JavaScript.

## Executar localmente

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Linux/macOS

```bash
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abra `http://127.0.0.1:5000`.

## Estrutura

- `app.py`: rotas Flask, conteúdo do site e geração da mensagem de orçamento para WhatsApp.
- `templates/index.html`: página principal.
- `static/css/style.css`: identidade visual e responsividade.
- `static/js/main.js`: menu mobile, FAQ, animações e lightbox.
- `static/img/`: imagens fornecidas pela Manusacadas, otimizadas para web.
- `static/video/`: vídeos fornecidos pela Manusacadas.

## WhatsApp

O número configurado é `55 11 99127-0454`. O formulário não grava dados: ele redireciona para o WhatsApp com a mensagem preenchida.
