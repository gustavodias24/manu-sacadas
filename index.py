from flask import Flask, render_template, request, redirect, url_for, Response
from urllib.parse import quote
import os

app = Flask(__name__)

WHATSAPP_NUMBER = "5511991270454"
PHONE_DISPLAY = "(11) 99127-0454"

SERVICES = [
    {
        "icon": "tools",
        "title": "Manutenção de sacadas",
        "description": "Manutenção preventiva e corretiva para manter o envidraçamento funcionando com segurança e suavidade.",
    },
    {
        "icon": "align",
        "title": "Regulagem e alinhamento",
        "description": "Ajustes para folhas desalinhadas, com folgas ou dificuldade para abrir e fechar.",
    },
    {
        "icon": "panel",
        "title": "Cortinas de vidro",
        "description": "Revisão e manutenção de sistemas de cortina de vidro em sacadas e varandas.",
    },
    {
        "icon": "roller",
        "title": "Troca de roldanas",
        "description": "Substituição de roldanas desgastadas para recuperar o deslizamento e reduzir ruídos.",
    },
    {
        "icon": "brush",
        "title": "Troca de escovas",
        "description": "Renovação de escovas ressecadas ou danificadas para melhorar o acabamento e a vedação.",
    },
    {
        "icon": "glass",
        "title": "Colagem de vidros",
        "description": "Correção de vidros com necessidade de fixação, com atenção aos pontos de apoio do sistema.",
    },
    {
        "icon": "shield",
        "title": "Vedações",
        "description": "Ajustes de vedação para reduzir entradas de vento e água em pontos do envidraçamento.",
    },
    {
        "icon": "unlock",
        "title": "Destravamento de vidros",
        "description": "Atendimento para folhas travadas ou com movimentação comprometida.",
    },
]

SIGNS = [
    "Vidros difíceis de abrir ou fechar",
    "Entrada de água ou vento",
    "Ruídos ao movimentar as folhas",
    "Escovas ressecadas",
    "Roldanas desgastadas",
    "Vidros com folgas ou desalinhados",
]

GALLERY = [
    {"src": "img/trabalho-tecnico.webp", "alt": "Técnico realizando manutenção no envidraçamento de uma sacada"},
    {"src": "img/roldanas-trilho.webp", "alt": "Roldanas do sistema de envidraçamento sobre o trilho"},
    {"src": "img/sacada-manutencao.webp", "alt": "Sacada durante serviço de manutenção do envidraçamento"},
    {"src": "img/mecanismo-superior.webp", "alt": "Detalhe do mecanismo superior do envidraçamento"},
    {"src": "img/trilho-vidro.webp", "alt": "Detalhe de trilho e folhas de vidro da sacada"},
    {"src": "img/vista-sacada.webp", "alt": "Vista de sacada com envidraçamento e rede de proteção"},
    {"src": "img/pecas-roldanas.webp", "alt": "Peças e roldanas removidas durante manutenção"},
    {"src": "img/ponto-reparo.webp", "alt": "Detalhe de ponto de reparo no trilho da sacada"},
]

FAQS = [
    {
        "q": "Quais tipos de problema vocês atendem?",
        "a": "Atendemos manutenção, regulagem e alinhamento, cortinas de vidro, troca de roldanas e escovas, colagem, vedações, destravamentos e outras necessidades relacionadas ao envidraçamento de sacadas.",
    },
    {
        "q": "Minha sacada está fazendo barulho. É sinal de manutenção?",
        "a": "Pode ser. Ruídos, dificuldade de movimentação, folgas e desgaste de roldanas ou escovas são alguns sinais de que o sistema merece uma avaliação.",
    },
    {
        "q": "Vocês atendem na Grande São Paulo?",
        "a": "Sim. A Manusacadas informa atendimento em toda a Grande São Paulo. Envie sua localização pelo WhatsApp para confirmar a disponibilidade.",
    },
    {
        "q": "Como solicito um orçamento?",
        "a": "Você pode clicar em qualquer botão de WhatsApp do site ou preencher o formulário. A mensagem será aberta pronta para envio ao número da Manusacadas.",
    },
    {
        "q": "Quem realiza o atendimento?",
        "a": "O contato comercial é com Alex Sandro de Faria, da Manusacadas. Pelo WhatsApp você pode enviar fotos e explicar o que está acontecendo com a sua sacada.",
    },
]

@app.route("/")
def home():
    return render_template(
        "index.html",
        services=SERVICES,
        signs=SIGNS,
        gallery=GALLERY,
        faqs=FAQS,
        whatsapp_number=WHATSAPP_NUMBER,
        phone_display=PHONE_DISPLAY,
    )

@app.post("/orcamento")
def orcamento():
    nome = request.form.get("nome", "").strip()
    bairro = request.form.get("bairro", "").strip()
    problema = request.form.get("problema", "").strip()

    lines = ["Olá, Manusacadas! Gostaria de solicitar um orçamento pelo site."]
    if nome:
        lines.append(f"Nome: {nome}")
    if bairro:
        lines.append(f"Bairro/Cidade: {bairro}")
    if problema:
        lines.append(f"Serviço/Problema: {problema}")

    message = quote("\n".join(lines))
    return redirect(f"https://wa.me/{WHATSAPP_NUMBER}?text={message}", code=302)

@app.route("/robots.txt")
def robots():
    body = "User-agent: *\nAllow: /\nSitemap: /sitemap.xml\n"
    return Response(body, mimetype="text/plain")

@app.route("/sitemap.xml")
def sitemap():
    base = request.url_root.rstrip("/")
    body = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{base}/</loc><changefreq>monthly</changefreq><priority>1.0</priority></url>
</urlset>'''
    return Response(body, mimetype="application/xml")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=os.getenv("FLASK_DEBUG") == "1")
