
import streamlit as st
import time, random
from pathlib import Path
import base64
import mimetypes
from PIL import Image
from io import BytesIO

st.set_page_config(page_title="L'âme des créatures", layout="wide")
ROOT = Path(__file__).parent

# Musique d'ambiance du jeu
musique = ROOT / 'assets' / 'ambiance.mp3'

if musique.is_file():
    st.audio(str(musique), autoplay=True, loop=True)

# Jeux vidéos choisis
ART = [
    ('Mouthwashing', 'Wrong Organ', '2024', 'mouthwashing.jpeg'),
    ('Silent Hill 2', 'Masashi Tsuboyama', '2001', 'silenthill2.png'),
    ('Iron Lung', 'David Szymanski', '2022', 'ironlung.jpg'),
    ('In Stars and Time', 'Adrienne Bazir', '2023', 'instarsandtime.jpg'),
    ('Happy game', 'Amanita Design', '2021', 'happygame.jpg'),
    ('Little Nightmares', 'Tarsier Studios', '2017', 'littlenightmares.jpg'),
    ('Outlast 2', 'Red Barrels', '2017', 'outlast2.jpg'),
    ('What Remains of Edith Finch', 'Giant Sparrow', '2017', 'whatremainsofedithfinch.jpg')
]

# Questionnaire
Q = [
    ('Quel est ton genre ? ', ['Femme','Homme','Autre']),
    ('Dans quelle tranche d\'âge es-tu ?', ['67','Skype','Skyblog']),
    ('Quelle est la meilleure façon de mourir, selon toi ?', ['Noyé','Brûlé','Dévoré']),
    ('Si ton reflet pouvait parler, quelle chose horrible révélerait-il sur toi ?', ['La colère','L’avarice','La paresse']),
    ('Serais-tu capable de t\'abandonner ?', ['Oui','Non','Je ne sais pas']),
    ('La chose qui te hante', ['Un souvenir','Une personne','Une créature']),
    ('Si tu apprenais que tu vivais dans une simulation...', ['Je me révolterais','Je n\'ai pas le choix','Cela ne change rien']),
    ('Tu ferais tout pour ...', ['Être aimé','Être libre','Être immortel']),
    ('Comment exprimes-tu ton affection ?', ['Je fais des câlins','J’offre des cadeaux','Je conserve une mèche de cheveux']),
    ('Qu’aimerais-tu qu’il reste de toi après ta disparition ?', ['Une photographie','Une odeur','Mon esprit'])
]

# Sauvegarde de la progression du joueur
S = st.session_state

for k,v in dict(page='menu', answers=[], tries=0, escapes=0, parts=[]).items():
    if k not in S:
        S[k] = v

def go(page):
    S.page = page
    st.rerun()

def start():
    S.answers = []
    S.parts = []
    go('questions')
# Catégories de la créature
CATEGORIES = [
    'silhouette',
    'yeux',
    'bouche',
    'brasjambes',
    'cheveux',
    'excroissances'
]

# Générer les éléments selon les réponses
def generer_elements(reponses):

    choix = [
        reponses[0],
        reponses[1],
        reponses[3],
        reponses[4],
        (reponses[5] + reponses[6] + reponses[8]) / 3,
        reponses[7],
        (reponses[2] + reponses[9]) / 2
    ]

    elements = {}

    for categorie, reponse in zip(CATEGORIES, choix):

        dossier = ROOT / 'assets' / 'creatures' / categorie

        # Récupérer les dessins disponibles
        fichiers = sorted(dossier.glob('*.png'))

        # Si la catégorie contient des dessins
        if fichiers:

            # Tirage aléatoire influencé par les réponses
            poids = [
                1 / (1 + abs(i * 2 / max(len(fichiers)-1, 1) - reponse))
                for i in range(len(fichiers))
            ]

            elements[categorie] = random.choices(
                fichiers, weights=poids, k=1
            )[0].name

    return elements


# Assembler les éléments de la créature
def assembler_creature(elements):

    creature = Image.new('RGBA', (1024,1536), (0,0,0,0))

    ordre = [
        'silhouette',
        'brasjambes',
        'yeux',
        'bouche',
        'cheveux',
        'excroissances'
    ]

    for categorie in ordre:

        # Ignorer les catégories encore vides
        if categorie not in elements:
            continue

        # Récupérer le dessin sélectionné
        fichier = (
            ROOT / 'assets' / 'creatures'
            / categorie / elements[categorie]
        )

        if fichier.is_file():

            image = Image.open(fichier).convert('RGBA')
            image = image.resize((1024,1536))

            creature = Image.alpha_composite(creature, image)

    return creature

idx = len(S.answers)

# Mélanger les images des jeux vidéos
if "art_queue" not in S:
    S.art_queue = list(range(len(ART)))
    random.shuffle(S.art_queue)
    S.image_key = None

# Changer l'image à chaque page ou question
image_key = (S.page, idx)

if S.get("image_key") != image_key or "art_index" not in S:
    S.image_key = image_key

    # Quand toutes les images sont passées, on les mélange à nouveau
    if not S.art_queue:
        S.art_queue = list(range(len(ART)))
        random.shuffle(S.art_queue)

        # Pour ne pas avoir deux fois la même image à la suite
        if S.art_queue[-1] == S.get("art_index"):
            S.art_queue[-1], S.art_queue[0] = S.art_queue[0], S.art_queue[-1]

    S.art_index = S.art_queue.pop()

# Récupérer les informations du jeu vidéo
a = S.art_index
title, author, date, filename = ART[a]
p = ROOT / 'assets' / filename

# Image de fond
bg = "none"

if p.is_file():
    mime = mimetypes.guess_type(str(p))[0] or "image/jpeg"
    data = base64.b64encode(p.read_bytes()).decode()

    bg = f'url("data:{mime};base64,{data}")'

# Apparence du jeu
st.markdown(f'''<style>

/* Police des questions */
.stApp h2 {{
    font-family:'Courier New', monospace;
    font-weight:400;
    font-size:24px;
    letter-spacing:1px;
}}



.stApp {{
    background:#10110f;
    color:#d5cbb8;
}}

.stApp::before {{
    content:"";
    position:fixed;
    top:0;
    right:0;
    width:50vw;
    height:100vh;
    background-image:{bg};
    background-size:cover;
    background-position:center;
    background-repeat:no-repeat;
    pointer-events:none;
    filter: blur(3px) brightness(0.75);
    transform: scale(1.02);
}}

[data-testid="stHeader"] {{
    background:transparent;
}}

.block-container {{
    padding-top:12vh;
    padding-bottom:8rem;
    max-width:100%;
}}

.stApp h1,.stApp h2,.stApp h3 {{
    font-family:Georgia,serif;
    color:#ded6c5;
    font-weight:400;
    letter-spacing:.05em;
}}

.stApp p,.stApp label {{
    color:#d5cbb8;
}}

.stButton button {{
    background:rgba(15,16,14,.8);
    color:#d5cbb8;
    border:1px solid #716b5e;
    border-radius:0;
    min-height:3.4rem;
    width:100%;
    text-align:left;
}}

.stButton button:hover {{
    color:#fff;
    border-color:#a04b45;
    background:#492724;
}}

.cartel {{
    position:fixed;
    bottom:18px;
    right:22px;
    background:rgba(10,10,9,.85);
    padding:12px 20px;
    border-left:2px solid #8c7965;
    font-family:Georgia;
    z-index:5;
    max-width:80vw;
    color:#d5cbb8;
}}

.meta {{
    font-family:monospace;
    letter-spacing:.18em;
    color:#a79a87;
    font-size:12px;
}}

@media(max-width:700px) {{
    .cartel {{position:static;}}
    .block-container {{padding-top:3rem;}}
}}

/* Police des questions */
.stApp h2 {{
    font-family:'Courier New', monospace;
    font-weight:400;
    font-size:24px;
    letter-spacing:1px;
}}
/* Bouton de téléchargement */
div[data-testid="stDownloadButton"] button {{
    background-color: black !important;
    color: red !important;
    border: 1px solid red !important;
}}

div[data-testid="stDownloadButton"] button p {{
    color: red !important;
}}

/* Au survol de la souris */
div[data-testid="stDownloadButton"] button:hover {{
    background-color: #200000 !important;
    color: red !important;
    border-color: red !important;
}}
</style>''', unsafe_allow_html=True)

st.markdown(
    '<div class="meta">ARCHIVES DES ANOMALIES HUMAINES / V.0.0.67</div>',
    unsafe_allow_html=True
)

left, right = st.columns([1,1])

with left:

    # Menu principal
    if S.page == 'menu':

        st.title("L’ÂME DES CRÉATURES")
        st.write('Comment souhaites-tu commencer ?')

        if st.button('▸  Créer son avatar'):
            start()

        if st.button('▸  Quitter le jeu'):
            S.tries += 1
            go('quit')

        if st.button('▸  Fuir'):
            S.escapes += 1
            go('escape')

        # Si le joueur essaye de quitter
    elif S.page == 'quit':

        st.title('Ah oui ?')

        messages = [
            'Ce n\'est pas un jeu. Tu ne peux pas partir.',
            'Pourquoi tu l\'abandonnes ?',
            'Cliquer sur "Quitter le jeu" ne te sauvera pas.'
        ]

        st.write(messages[min(S.tries-1,2)])

        if st.button('Cliquer pour continuer'):
            go('menu')

    # Si le joueur essaye de fuir
    elif S.page == 'escape':

        # Cri
        son = ROOT / 'assets' / 'cri.mp3'

        if son.is_file():
            st.audio(str(son), autoplay=True)

        st.title('Ah oui ?')

        if S.escapes > 1:
            st.write("Que caches-tu ?")
        else:
            st.write('Tu ne peux pas fuir. Tu es déjà dedans.')

        if st.button('Cliquer pour continuer'):
            go('menu')

    # Les questions
    elif S.page == 'questions':

        st.caption(f'NAISSANCE — {idx+1:02d} / 10')
        st.progress(idx/10)
        st.header(Q[idx][0])

        for i,answer in enumerate(Q[idx][1]):

            if st.button(answer, key=f'q{idx}_{i}'):

                S.answers.append(i)

                if len(S.answers) == 10:
                    go('mutation')

                st.rerun()

        if st.button('← Retour'):

            if S.answers:
                S.answers.pop()
                st.rerun()

            go('menu')

    # Création de la créature
    elif S.page == 'mutation':

        st.title('Métamorphose')

        bar = st.progress(0)
        msg = st.empty()

        etapes = [
            'Extraction de l’âme…',
            'Déformation du visage…',
            'Implantation des dents…',
            'Construction des membres…',
            'Réveil de la créature…'
        ]

        for i,t in enumerate(etapes):
            msg.write(t)
            bar.progress((i+1)/5)
            time.sleep(.65)

                
        # Génération de la créature
        S.parts = generer_elements(S.answers)

        go('result')

    # Résultat final
    elif S.page == 'result':

        st.title('Quelque chose est née.')
        st.write('Un air de déjà-vu te traverse. Tu as l’impression de l’avoir toujours connue.')

        # Assemblage de la créature
        creature = assembler_creature(S.parts)

        # Affichage de la créature
        st.image(creature, width=450)
        # Télécharger la créature
        buffer = BytesIO()
        creature.save(buffer, format='PNG')

        st.download_button(
            label='Télécharger ma créature',
            data=buffer.getvalue(),
            file_name='ma_creature.png',
            mime='image/png'
        )
        with st.expander('Dossier anatomique'):

            for partie, fichier in S.parts.items():

                st.write(
                    f'{partie.capitalize()} — variante {Path(fichier).stem}'
                )

        if st.button('Adopter la créature'):
            go('adopt')

        if st.button('Abandonner la créature'):
            go('abandon')

    # Fin du jeu
    else:

        if S.page == 'adopt':
            st.title('Elle restera près de toi.')
        else:
            st.title('Elle attendra ton retour.')

        if st.button('Retour au menu'):
            go('menu')

    st.caption('Expérience fictive d’horreur. Tu peux partir à tout moment.')

# Cartel du jeu vidéo affiché
st.markdown(
    f'<div class="cartel"><i>{title}</i> — {date}<br>{author}</div>',
    unsafe_allow_html=True
)

# Vérifier si une image est manquante
if not p.is_file():
    with right:
        st.warning(f'Image introuvable : assets/{filename}')

