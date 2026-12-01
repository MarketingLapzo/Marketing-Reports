"""Aclara los términos en todo el texto visible: impresiones (alcance),
interacciones (engagement), tasa de interacción (engagement rate)."""
import re
_REGLAS = [
    (re.compile(r'(?<![(÷] )(?<!\()\b([Ii])mpresiones\b(?! \(alcance\))(?!, alcance)'), r'\1mpresiones (alcance)'),
    (re.compile(r'(?<!\()\b([Ii])nteracciones\b(?! \(engagement)(?! ÷)'), r'\1nteracciones (engagement)'),
    (re.compile(r'\b([Tt])asa de interacción\b(?! \(engagement rate\))'), r'\1asa de interacción (engagement rate)'),
]
def texto(t):
    for rx, rep in _REGLAS: t = rx.sub(rep, t)
    return t
_TROZOS = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>|<!--.*?-->|<[^>]+>)', re.S | re.I)
def html(h):
    partes = _TROZOS.split(h)
    return ''.join(p if i % 2 else texto(p) for i, p in enumerate(partes))
