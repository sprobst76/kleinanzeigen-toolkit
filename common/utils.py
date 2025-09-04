
from jinja2 import Template

PLAIN_TEMPLATE = Template("""
Titel: {{ title }}

Beschreibung (kurz):
{{ short_desc }}

Beschreibung (ausführlich):
{{ long_desc }}

Details:
{% for b in bullets %}- {{ b }}
{% endfor %}

Abholung/Versand:
{{ shipping_block }}

Preisempfehlung: {{ price_tip }}
""")

def render_plain(payload: dict) -> str:
    return PLAIN_TEMPLATE.render(**payload)
