#!/usr/bin/env python3
"""Write the website in Portuguese: dist/pt.html, dist/picker-pt.html and dist/test-pt.html, from the English pages.

Each text below has to be in its page as often as it says, so a text that changes in English stops this until its
translation is here, too.
"""
import json
from pathlib import Path

from test_page import SAMPLES

DIST = Path(__file__).resolve().parent / "dist"
LANG = ('<html lang="en">', '<html lang="pt">')
LINKS = {"index.html": "pt.html", "picker.html": "picker-pt.html", "test.html": "test-pt.html"}

SITE = [
    LANG,
    ("<title>Flags Revamp font</title>", "<title>Tipo de letra Flags Revamp</title>"),
    ("Website of the Flags Revamp font, a type specimen", "Portuguese website of the Flags Revamp font, a type specimen"),
    ("A font with every country's flag, all emojis in every skin tone, and text in more than 25 scripts.",
     "Um tipo de letra com as bandeiras de todos os países, todos os emojis em todos os tons de pele e texto em mais de 25 escritas."),
    ('<link rel="alternate" hreflang="pt" href="pt.html">', '<link rel="alternate" hreflang="en" href="index.html">'),
    ('<a href="pt.html" hreflang="pt" lang="pt">Português</a>', '<a href="index.html" hreflang="en" lang="en">English</a>'),
    (">Find and copy<", ">Procurar e copiar<"),
    (">Download</a><a", ">Transferir</a><a"),
    (">Test your device<", ">Testar o dispositivo<"),
    ("Every country’s flag, every emoji and text in more than 25 scripts, in one font. Try it:",
     "As bandeiras de todos os países, todos os emojis e texto em mais de 25 escritas, num só tipo de letra. Experimente:"),
    ("Text to try the font", "Texto para experimentar o tipo de letra"),
    (">Regular</button>", ">Normal</button>"),
    (">Bold</button>", ">Negrito</button>"),
    (">Italic</button>", ">Itálico</button>"),
    (">Bold Italic</button>", ">Negrito itálico</button>"),
    ("<label>Size ", "<label>Tamanho "),
    ("Flags that others leave out", "Bandeiras que os outros deixam de fora"),
    ("States, provinces and cantons too", "Também estados, províncias e cantões"),
    ("All of the United States, Canada, Brazil, Germany, Austria and Switzerland, most of Spain and Italy, and other regions, "
     "such as the Azores and Kurdistan.",
     "Todos os dos Estados Unidos, do Canadá, do Brasil, da Alemanha, da Áustria e da Suíça, a maior parte de Espanha e de Itália, "
     "e outras regiões, como os Açores e o Curdistão."),
    (">See them with their names<", ">Ver com os nomes<"),
    ("Glossy emojis, in every skin tone", "Emojis brilhantes, em todos os tons de pele"),
    ("All 1,665 emojis, drawn after Google’s Noto 3D, and 2,040 more for the skin tones, couples included.",
     "Todos os 1665 emojis, desenhados a partir do Noto 3D da Google, e mais 2040 para os tons de pele, casais incluídos."),
    ('aria-label="Skin tone"', 'aria-label="Tom de pele"'),
    ("Text the world writes", "O texto que o mundo escreve"),
    ("Noto Sans for more than 25 scripts, with real bold and italics. Chinese, Japanese and Korean are not included.",
     "Noto Sans para mais de 25 escritas, com negrito e itálico verdadeiros. Chinês, japonês e coreano não estão incluídos."),
    ("<h2>Get it</h2>", "<h2>Obter</h2>"),
    ("Windows, Mac and Linux", "Windows, Mac e Linux"),
    (">Regular, ", ">Normal, "),
    ("Open the file and choose Install. For real bold and italics, add ",
     "Abra o ficheiro e escolha Instalar. Para negrito e itálico verdadeiros, junte "),
    (">Bold</a>", ">Negrito</a>"),
    (">Italic</a> and <a", ">Itálico</a> e <a"),
    (">Bold Italic</a>. Then pick Flags Revamp in your program.", ">Negrito itálico</a>. Depois escolha Flags Revamp no seu programa."),
    ("<h3>Phones</h3>Phones mostly keep to their own fonts. The font works on websites, and in apps that let you add a font file.",
     "<h3>Telemóveis</h3>Os telemóveis quase só usam os seus próprios tipos de letra. Este funciona em sites e em aplicações que "
     "deixam juntar um ficheiro de tipo de letra."),
    ("<h3>Only the flags</h3>", "<h3>Só as bandeiras</h3>"),
    (">Flags, ", ">Bandeiras, "),
    ("To put next to a font you already use, for example in your own program.",
     "Para juntar a um tipo de letra que já usa, por exemplo no seu próprio programa."),
    ("<h3>Websites</h3>Copy the <code>web</code> folder to your site. Browsers fetch only what a page uses: about 80 KB for English text.",
     "<h3>Sites</h3>Copie a pasta <code>web</code> para o seu site. O navegador só vai buscar o que a página usa: cerca de 80 KB para "
     "um texto em português."),
    ("Good to know", "Bom saber"),
    ("Others see the flags only if they have the font, or if your page or program brings it along. In a message, they see what "
     "their own device draws.",
     "As outras pessoas só veem estas bandeiras se tiverem o tipo de letra, ou se a sua página ou programa o trouxer. Numa mensagem, "
     "veem o que o dispositivo delas desenha."),
    ("Older programs show about half of the skin tones in yellow, such as those of couples; hands and faces always have theirs. "
     "Where colour fonts do not work at all, flags and emojis are black and white.",
     "Programas mais antigos mostram cerca de metade dos tons de pele em amarelo, como os dos casais; as mãos e as caras têm sempre os "
     "seus. Onde os tipos de letra a cores não funcionam, as bandeiras e os emojis ficam a preto e branco."),
    ("Based on BabelStone Flags by Andrew West, who did not make or endorse this version. SIL Open Font License 1.1. Text from "
     "Google’s Noto fonts, emojis traced from Google’s Noto 3D pictures, added flags from Wikimedia Commons.",
     "Baseado no BabelStone Flags de Andrew West, que não fez nem apoia esta versão. Licença SIL Open Font License 1.1. Texto dos tipos "
     "de letra Noto da Google, emojis traçados a partir das imagens Noto 3D da Google, bandeiras acrescentadas da Wikimedia Commons."),
    ("countries and territories, some of them former ones. Windows has no flags for any of them, only letters.",
     "países e territórios, alguns deles já extintos. O Windows não tem bandeiras para nenhum, só letras."),
    ('["Yellow", "Light", "Medium-light", "Medium", "Medium-dark", "Dark"]',
     '["Amarelo", "Claro", "Médio-claro", "Médio", "Médio-escuro", "Escuro"]'),
    *[(f'"{en}"', f'"{pt}"') for en, pt in {
        "Ethiopia": "Etiópia", "Greece": "Grécia", "Ukraine": "Ucrânia", "Saudi Arabia": "Arábia Saudita", "Israel": "Israel",
        "India": "Índia", "Bangladesh": "Bangladeche", "Sri Lanka": "Sri Lanca", "Thailand": "Tailândia", "Laos": "Laos",
        "Cambodia": "Camboja", "Myanmar": "Mianmar", "Armenia": "Arménia", "Georgia": "Geórgia", "Maldives": "Maldivas",
        "Bhutan": "Butão", "Vietnam": "Vietname", "Nunavut": "Nunavut"}.items()],
]

PICKER = [
    LANG,
    ("<title>Flag and emoji picker</title>", "<title>Bandeiras e emojis para copiar</title>"),
    ("Emoji picker and flag picker drawn", "Portuguese page: emoji picker and flag picker drawn"),
    ("<h1>Flags and emojis</h1>", "<h1>Bandeiras e emojis</h1>"),
    ("Search: heart, coração, Brazil, US-OH", "Procurar: coração, heart, Brasil, BR-SP"),
    ("Search flags and emojis", "Procurar bandeiras e emojis"),
    ("Clear the search", "Limpar a procura"),
    ('aria-label="Skin tone"', 'aria-label="Tom de pele"'),
    ('title="Skin tone"', 'title="Tom de pele"'),
    ('aria-label="Groups"', 'aria-label="Grupos"'),
    ("Drawn in Flags Revamp. Pasted elsewhere, an emoji or flag takes the look of that app's own font, unless the app uses this one. "
     "Emojis are Google's Noto 3D, names from emojibase and Unicode CLDR.",
     "Desenhado com Flags Revamp. Colado noutro sítio, um emoji ou bandeira fica com o aspeto do tipo de letra dessa aplicação, a não "
     "ser que ela use este. Os emojis são o Noto 3D da Google, os nomes vêm do emojibase e do Unicode CLDR."),
    ('["yellow", "light", "medium-light", "medium", "medium-dark", "dark"]',
     '["amarelo", "claro", "médio-claro", "médio", "médio-escuro", "escuro"]'),
    ("<span>Skin tone</span>", "<span>Tom de pele</span>"),
    ('aria-pressed="${!query && t === tab}">${t}</button>', 'aria-pressed="${!query && t === tab}">${GROUPS[t]}</button>'),
    ('grid("Countries and regions", flags)', 'grid("Países e regiões", flags)'),
    ("Nothing found for “${esc(query)}”. Try one word, such as a colour, a feeling or a country.",
     "Nada encontrado para “${esc(query)}”. Experimente uma palavra, como uma cor, um sentimento ou um país."),
    ("Copied recently", "Copiados há pouco"),
    ('<button id="forget">Clear</button>', '<button id="forget">Limpar</button>'),
    (": grid(tab, mine))", ": grid(GROUPS[tab], mine))"),
    ("The browser did not allow it. Select the picture here and copy it.", "O navegador não deixou. Selecione aqui a imagem e copie-a."),
    ("A proposed flag: it shows only where this font is used.", "Uma bandeira proposta: só aparece onde este tipo de letra é usado."),
    ("Most apps show a plain black flag, unless they use this font.",
     "A maioria das aplicações mostra uma simples bandeira preta, a não ser que use este tipo de letra."),
    ('${done ? "Copied" : "Could not copy"} ${esc(name)}', '${done ? "Copiado:" : "Não foi possível copiar:"} ${esc(name)}'),
    ('<script src="picker.js"></script>\n', '<script src="picker.js"></script>\n'),  # NAMES goes here
]

TEST = [
    LANG,
    ("<title>Flags Revamp device test</title>", "<title>Teste do Flags Revamp neste dispositivo</title>"),
    ("Test page for the Flags Revamp font.", "Portuguese test page for the Flags Revamp font."),
    ("Does it work on this device?", "Funciona neste dispositivo?"),
    ("Drawing the samples…", "A desenhar as amostras…"),
    ("From this website", "A partir deste site"),
    ("The browser fetches the font. This should work on every phone and computer.",
     "O navegador vai buscar o tipo de letra. Isto deve funcionar em qualquer telemóvel ou computador."),
    ("<h2>Installed on this device</h2>", "<h2>Instalado neste dispositivo</h2>"),
    ("In your programs", "Nos seus programas"),
    ("With the font installed, choose Flags Revamp in a program such as Word, paste this line and compare it with the pictures above:",
     "Com o tipo de letra instalado, escolha Flags Revamp num programa como o Word, cole esta linha e compare-a com as imagens acima:"),
    ("<h2>Report</h2><p>Copy this and send it along with anything that looked wrong.</p>",
     "<h2>Relatório</h2><p>Copie isto e envie-o com qualquer coisa que tenha parecido errada.</p>"),
    ('aria-label="Report"', 'aria-label="Relatório"'),
    (">Copy the report<", ">Copiar o relatório<"),
    ("${sample.name}, as it should look", "${sample.name}, como deve ser"),
    ('"Matches" : "Looks different"', '"Igual" : "Diferente"'),
    (">Should be<", ">Deve ser<"),
    (">This device<", ">Este dispositivo<"),
    ("${sample.name}, as this device draws it", "${sample.name}, como este dispositivo desenha"),
    ("The font is installed here, and these rows use it. If many look different, an older version may be installed: remove that first.",
     "O tipo de letra está instalado aqui, e estas linhas usam-no. Se muitas parecerem diferentes, pode estar instalada uma versão mais "
     "antiga: remova-a primeiro."),
    ("The font is not installed here, or the browser hides that. On a computer, install FlagsRevamp.ttf, restart the browser and open "
     "this page again.",
     "O tipo de letra não está instalado aqui, ou o navegador esconde-o. Num computador, instale o FlagsRevamp.ttf, reinicie o navegador "
     "e abra esta página outra vez."),
    ("${wrong} of ${web.length + (own?.length || 0)} samples look different here.",
     "Aqui, ${wrong} de ${web.length + (own?.length || 0)} amostras ${wrong === 1 ? \"parece diferente\" : \"parecem diferentes\"}."),
    ("All ${web.length + (own?.length || 0)} samples match.", "Todas as ${web.length + (own?.length || 0)} amostras estão iguais."),
    ('" The font is not installed."', '" O tipo de letra não está instalado."'),
    ("The test stopped: ", "O teste parou: "),
    ('done ? "Copied" : "Select the text above and copy it"', 'done ? "Copiado" : "Selecione o texto acima e copie-o"'),
    ('<script src="test.js"></script>\n', '<script src="test.js"></script>\n'),  # NAMES goes here
]

GROUPS = {"Smileys": "Caras", "People": "Pessoas", "Nature": "Natureza", "Food": "Comida", "Travel": "Viagens",
          "Activities": "Atividades", "Objects": "Objetos", "Symbols": "Símbolos", "Flags": "Bandeiras", "Countries": "Países",
          "Regions": "Regiões"}

# The names and hints of the samples in test_page.py. The report stays in English, for whoever reads it.
SAMPLE_TEXTS = {
    "Country flags": "Bandeiras de países", "Regions": "Regiões", "Special flags": "Bandeiras especiais", "Emojis": "Emojis",
    "Skin tones": "Tons de pele", "Couples in two tones": "Casais com dois tons", "Joined emojis": "Emojis combinados",
    "Signs": "Sinais", "Regular": "Normal", "Bold": "Negrito", "Italic": "Itálico", "Other scripts": "Outras escritas",
    "Letters instead of flags mean that the font is not used.": "Letras em vez de bandeiras: o tipo de letra não está a ser usado.",
    "Black flags mean that this program does not join tag characters.":
        "Bandeiras pretas: este programa não junta os caracteres de etiqueta.",
    "Two pictures instead of one mean that joining does not work.": "Duas imagens em vez de uma: a combinação não funciona.",
    "Another style means that this program prefers its own emojis.": "Outro estilo: este programa prefere os seus próprios emojis.",
    "Coloured squares mean that tones are not joined.": "Quadrados coloridos: os tons não são combinados.",
    "All yellow is expected in older programs.": "Tudo amarelo é de esperar em programas mais antigos.",
    "Plain digits must stay text.": "Os algarismos simples têm de continuar a ser texto.",
}

# Names in Portuguese first, also of the countries that regions are listed under.
SWAP = """<script>
{
const COUNTRY = new Map(ITEMS.filter(i => i[2] === "Countries").map(i => [i[1], i[4]]));
for (const i of ITEMS) {
  if (i[4]) [i[1], i[4]] = [i[4], i[1]];
  if (i[2] === "Regions") i[6] = COUNTRY.get(i[6]) || i[6];
}
}
</script>
"""


def translate(name, pairs):
    page = (DIST / name).read_text("utf-8")
    places = []
    for english, portuguese in pairs:
        count = page.count(english)
        assert count == 1, f"{name}: found {count} times: {english}"
        places.append((page.index(english), english, portuguese))
    out, at = [], 0
    for start, english, portuguese in sorted(places):
        assert start >= at, f"{name}: overlaps another text: {english}"
        out += page[at:start], portuguese
        at = start + len(english)
    page = "".join(out) + page[at:]
    for old, new in LINKS.items():
        if (old, name) != ("index.html", "index.html"):  # there, the link to the English page
            page = page.replace(f'href="{old}"', f'href="{new}"')
    return page


def main():
    used = {json.loads(line.rstrip(",\n"))[2] for line in (DIST / "picker.js").read_text("utf-8").splitlines() if line.startswith('["')}
    assert used == GROUPS.keys(), used ^ GROUPS.keys()
    texts = {t for name, _, _, hint in SAMPLES for t in (name, hint) if t}
    assert texts == SAMPLE_TEXTS.keys(), texts ^ SAMPLE_TEXTS.keys()
    script = '<script src="picker.js"></script>\n'
    site = translate("index.html", SITE).replace(script, script + SWAP)
    picker = translate("picker.html", PICKER).replace(
        script, script + SWAP + f"<script>const GROUPS = {json.dumps(GROUPS, ensure_ascii=False)};</script>\n")
    names = json.dumps(SAMPLE_TEXTS, ensure_ascii=False)
    script = '<script src="test.js"></script>\n'
    test = translate("test.html", TEST).replace(
        script, script + f"<script>\n{{\nconst TEXTS = {names};\nfor (const s of SAMPLES) [s.name, s.hint] = [TEXTS[s.name], TEXTS[s.hint] || \"\"];\n}}\n</script>\n")
    for name, page in ((LINKS["index.html"], site), (LINKS["picker.html"], picker), (LINKS["test.html"], test)):
        (DIST / name).write_text(f"{page.split(chr(10), 1)[0]}\n<!-- Written by portuguese.py -->\n{page.split(chr(10), 1)[1]}", "utf-8")
        print(name, len(page))


if __name__ == "__main__":
    main()
