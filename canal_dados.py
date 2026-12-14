#!/usr/bin/env python3
"""Configuração do canal divulgado no livreto e no kit de divulgação.

Preencha `link` com a URL pública do canal. Enquanto estiver vazio,
o livreto exibe apenas o @ do canal (sem botão e sem QR Code).
"""

CANAL = {
    "nome": "Classic.IA",
    "handle": "@classic.ia",
    # Ex.: "https://www.youtube.com/@classic.ia" ou "https://instagram.com/classic.ia"
    "link": "",
    "plataforma": "",  # Ex.: "YouTube", "Instagram", "WhatsApp"
    "chamada": "Gostou deste estudo? Acompanhe o canal",
    "descricao": (
        "Estudos bíblicos ilustrados, capítulo a capítulo, com material "
        "interativo para ler, refletir e compartilhar."
    ),
    "cta_botao": "Seguir o canal",
}


def qr_svg(link: str) -> str:
    """Gera QR Code em SVG inline. Retorna "" se não houver link ou se o segno não estiver instalado."""
    if not link:
        return ""
    try:
        import segno
    except ImportError:
        return ""
    return segno.make(link, error="m").svg_inline(
        scale=4, border=2, dark="#1a2744", light="#ffffff",
    )
