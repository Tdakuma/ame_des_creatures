<div align="center">

# L'ÂME DES CRÉATURES

*Et si notre personnalité pouvait prendre la forme d'une créature ?*

**WORKSHOP IA — DOCUMENTATION**

Université Rennes 2  
Master Création Numérique  
UFR Arts, Lettres, Communication  
2026 — 2027

**Thidaphone RIAND · Dilay SIMMSIR**  
**Gaëtan JOURDAINE · Juliette RIGAL**

![Python](https://img.shields.io/badge/Python-171717?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-750000?style=for-the-badge&logo=streamlit&logoColor=white)
![Krita](https://img.shields.io/badge/Krita-171717?style=for-the-badge&logo=krita&logoColor=white)

</div>

---

## 01 — Présentation du projet

Le but de ce workshop était de concevoir une intelligence artificielle locale par nos propres moyens, en nous aidant de nos connaissances, de tutoriels ou encore de l'intelligence artificielle.

L'idée était de comprendre le fonctionnement de notre propre programme, contrairement aux grandes IA dont il est difficile de comprendre tous les mécanismes.

Notre groupe a choisi de travailler sur un générateur d'images. Le principe est de créer une image à partir de plusieurs éléments graphiques, appelés « assets », et non de modifier une image déjà existante.

Nous avons décidé de partir sur un questionnaire de personnalité dont les réponses influencent l'apparence d'une créature.

Pour l'aspect visuel, nous nous sommes inspirés de l'univers des jeux vidéo d'horreur, notamment pour l'ambiance, les couleurs, les sons et l'apparence des créatures.

Au-delà de l'objectif du workshop, notre projet est aussi une manière d'expérimenter la représentation visuelle de traits de personnalité humains à travers une créature fictive.

---

## 02 — Déroulement du projet

### Les premières idées

Nous avons commencé par réfléchir au concept du projet, rechercher des références visuelles et nous répartir les différentes tâches au sein du groupe.

Nous voulions créer une expérience assez simple à utiliser, mais avec une ambiance particulière qui puisse immerger l'utilisateur dans un univers horrifique.

### La programmation

Pour commencer la programmation, nous avons utilisé ChatGPT Plus afin d'obtenir une première base de code en Python.

Les prompts ci-dessous sont une reconstitution des principales demandes, et non une transcription exacte des échanges.

<details>
<summary><b>Prompt 01 — Création de la base</b></summary>

> Dans le cadre d'un workshop IA, je voudrais créer un générateur de créatures en Python qui fonctionne localement. Les réponses à un questionnaire doivent influencer le choix des dessins. Peux-tu me faire une base simple à comprendre ?

</details>

<details>
<summary><b>Prompt 02 — Interface</b></summary>

> Je veux une interface Streamlit minimaliste, noire avec une écriture rouge, inspirée de Silent Hill et Outlast, avec un menu pour commencer ou quitter.

</details>

<details>
<summary><b>Prompt 03 — Questionnaire</b></summary>

> Je voudrais dix questions avec trois réponses possibles, affichées une par une. Comment enregistrer les réponses ?

</details>

<details>
<summary><b>Prompt 04 — Références vidéoludiques</b></summary>

> Je veux afficher les images de référence à droite et les questions à gauche. Les images doivent changer aléatoirement sans répétition avant la fin du cycle et être légèrement floues.

</details>

<details>
<summary><b>Prompt 05 — Son</b></summary>

> Comment ajouter une ambiance sonore et un cri avec mes fichiers MP3, sans afficher les lecteurs audio ?

</details>

<details>
<summary><b>Prompt 06 — Assemblage</b></summary>

> Comment sélectionner des PNG transparents selon les réponses et les superposer pour former une créature à partir d'un gabarit commun ?

</details>

<details>
<summary><b>Prompt 07 — Gestion des assets</b></summary>

> Les bras et les jambes sont dans brasjambes. Je veux que le programme détecte les PNG disponibles et ignore les dossiers vides.

</details>

<details>
<summary><b>Prompt 08 — Résultat</b></summary>

> Je veux afficher la créature, son dossier anatomique et proposer de l'adopter ou de l'abandonner.

</details>

<details>
<summary><b>Prompt 09 — Téléchargement</b></summary>

> Comment télécharger uniquement la créature en PNG transparent avec un bouton noir et rouge ?

</details>

<details>
<summary><b>Prompt 10 — Corrections</b></summary>

> Peux-tu corriger les erreurs en gardant mon style de code et m'expliquer précisément où faire les modifications ?

</details>

Cependant, le premier code proposé ne fonctionnait pas correctement. Il a donc fallu reprendre certaines parties, corriger les erreurs manuellement et adapter le code à ce que nous voulions faire.

Cela nous a permis de mieux comprendre le fonctionnement du programme au fur et à mesure de sa création.

### L'interface et le questionnaire

Une fois la base du programme fonctionnelle, nous avons commencé à travailler sur l'interface et à intégrer les questions ainsi que les différentes réponses possibles.

Nous avons choisi une interface assez minimaliste pour ne pas détourner l'attention de l'utilisateur.

Pour renforcer l'ambiance horrifique, nous avons ajouté :

- Un fond sombre et une typographie adaptée à l'univers du projet.
- Des images provenant de nos références vidéoludiques.
- Une musique d'ambiance.
- Des effets sonores.
- Différentes interactions avec l'utilisateur.

### La création des assets

En parallèle de la programmation, nous nous sommes réparti la création des différentes parties du corps de la créature.

| Catégorie | Élément graphique |
| :---: | :--- |
| 01 | Silhouettes |
| 02 | Visages |
| 03 | Yeux |
| 04 | Bouches |
| 05 | Bras et jambes |
| 06 | Cheveux |
| 07 | Excroissances |

Les différents dessins ont été réalisés et ajustés sur Krita à partir d'une silhouette de référence commune.

Chaque élément est enregistré au format PNG avec un fond transparent pour pouvoir être superposé aux autres.

La principale difficulté était de faire en sorte que les dessins réalisés par différentes personnes puissent correctement s'assembler, notamment au niveau des dimensions et des points d'attache.

### Le résultat final

Une fois les assets intégrés au programme, nous avons pu commencer à générer différentes créatures.

Le résultat final est une interface interactive qui permet à l'utilisateur de répondre à un questionnaire, de découvrir sa créature et de choisir ce qu'il souhaite en faire.

---

## 03 — Fonctionnement du programme

Lors du lancement du programme, une interface s'ouvre dans le navigateur Internet, accompagnée d'une musique d'ambiance.

L'utilisateur répond à dix questions qui apparaissent les unes après les autres. Chaque question possède trois propositions de réponse.

Les réponses influencent le choix des différents éléments graphiques, mais une part d'aléatoire est toujours présente.

Ainsi, deux personnes ayant répondu exactement de la même manière peuvent obtenir des créatures différentes.

À la fin du questionnaire, le programme récupère les assets sélectionnés et les superpose grâce à la bibliothèque Pillow.

Les images possèdent les mêmes dimensions de toile et sont positionnées à partir d'un gabarit commun, ce qui permet de former une seule image.

### Schéma de fonctionnement

```mermaid
flowchart TD
    A["Menu principal"] --> B["Questionnaire"]
    B --> C["Prise en compte des réponses"]
    C --> D["Sélection aléatoire pondérée des assets"]
    D --> E["Superposition des images"]
    E --> F["Créature finale"]
    F --> J["Dossier anatomique"]
    F --> G["Adopter"]
    F --> H["Abandonner"]
    F --> I["Télécharger"]

    classDef dark fill:#171717,color:#ffffff,stroke:#555555
    classDef horror fill:#750000,color:#ffffff,stroke:#aa0000

    class A,B,C,D,E,G,H,I,J dark
    class F horror
```

### La génération de la créature

Notre programme ne fonctionne pas exactement comme les grandes intelligences artificielles génératives.

Il ne crée pas de nouveaux dessins à partir de rien, mais assemble des éléments graphiques déjà présents dans ses dossiers.

Il s'agit donc d'une génération d'images basée sur un système de règles et de hasard, dont nous pouvons comprendre et modifier le fonctionnement.

Le programme fonctionne localement et n'a pas besoin de faire appel à une IA externe pour générer une créature.

### À la fin de l'expérience

L'utilisateur peut :

- Découvrir l'apparence de sa créature.
- Consulter son dossier anatomique.
- Télécharger son image au format PNG.
- Choisir de l'adopter ou de l'abandonner.

---

## 04 — Outils utilisés

| Outil | Utilisation |
| :--- | :--- |
| **Python** | Programmation du projet |
| **Streamlit** | Création de l'interface |
| **Pillow** | Assemblage des images |
| **Visual Studio Code** | Écriture et correction du code |
| **Krita** | Création et ajustement des assets |
| **ChatGPT Plus** | Aide à la programmation |
| **GitHub** | Partage du projet et documentation |

---

## 05 — Installation et utilisation

### Avant de commencer

Il est nécessaire d'avoir installé les logiciels suivants :

- [Python](https://www.python.org/downloads/)
- [Visual Studio Code](https://code.visualstudio.com/)

### Étape 1 — Télécharger le projet

- Télécharger le projet depuis GitHub en cliquant sur `Code`, puis `Download ZIP`.
- Décompresser le dossier téléchargé.
- Lancer Visual Studio Code.
- Ouvrir le dossier `ame_des_creatures`.
- Cliquer sur le fichier `app.py`.

### Étape 2 — Installer les bibliothèques (Windows)

Ouvrir le terminal dans Visual Studio Code et écrire la commande suivante :

```bash
py -m pip install streamlit Pillow
```

### Étape 3 — Lancer le programme (Windows)

Dans le terminal, écrire :

```bash
py -m streamlit run app.py
```

Sur macOS ou Linux, remplacer `py` par `python3` dans les deux commandes.

Une URL locale va alors se générer.

Cliquer sur celle-ci pour accéder au programme depuis son navigateur :

**[http://localhost:8501](http://localhost:8501)**

### Étape 4 — Utiliser le programme

Il suffit ensuite de lancer l'expérience depuis le menu principal, de répondre aux différentes questions et d'attendre la génération de sa créature.

> [!TIP]
> Pour profiter pleinement de l'expérience, il est conseillé d'activer le son.

---

## 06 — Organisation des fichiers

<details>
<summary><b>Voir l'organisation du projet</b></summary>

```text
ame_des_creatures/
│
├── app.py
├── README.md
│
└── assets/
    │
    ├── ambiance.mp3
    ├── cri.mp3
    │
    └── creatures/
        ├── silhouette/
        ├── visage/
        ├── yeux/
        ├── bouche/
        ├── brasjambes/
        ├── cheveux/
        └── excroissances/
```

</details>

### Ajouter ses propres assets

Il est possible de personnaliser le programme en ajoutant ses propres dessins dans les dossiers correspondants.

Pour que les images puissent correctement s'assembler, il faut respecter quelques conditions :

- Utiliser le format PNG.
- Avoir un fond transparent.
- Respecter les mêmes dimensions de toile.
- Utiliser la silhouette de référence pour positionner les éléments.

Les nouveaux dessins ajoutés dans les catégories existantes sont automatiquement pris en compte par le programme. Les dossiers vides sont ignorés.

Il est également possible de modifier le fichier `app.py` pour ajouter de nouvelles catégories, changer les questions ou personnaliser l'interface.

> [!IMPORTANT]
> Les images ne doivent pas être recadrées autour des dessins. Il est nécessaire de conserver les espaces transparents pour que les différents éléments puissent correctement se superposer.

---

## 07 — Difficultés rencontrées

La réalisation de ce projet n'a pas toujours été simple, notamment au niveau de la programmation et de l'assemblage des images.

Nous avons rencontré plusieurs difficultés :

- Corriger les erreurs du code généré par ChatGPT.
- Comprendre certaines parties du code.
- Gérer l'affichage des images et la lecture des sons.
- Adapter les dimensions des différents dessins.
- Faire correspondre les différentes parties du corps.
- Trouver un équilibre entre les réponses au questionnaire et la génération aléatoire.

Ces difficultés nous ont amenés à revoir plusieurs fois certaines parties du projet et à trouver progressivement des solutions.

---

## 08 — Améliorations possibles

Le manque de temps et les circonstances du workshop ne nous ont pas permis de développer entièrement toutes nos idées.

Voici quelques améliorations que nous pourrions apporter au projet :

- [ ] Ajouter davantage de questions avec des ambiances différentes : neutres, gênantes, drôles ou inquiétantes.
- [ ] Ajouter de nouveaux effets visuels et sonores.
- [ ] Créer des fonds spécifiques pour certaines questions.
- [ ] Augmenter le nombre d'assets disponibles.
- [ ] Améliorer la superposition des différentes parties du corps.
- [ ] Développer davantage le lien entre la personnalité et l'apparence de la créature.
- [ ] Ajouter des animations lors de la génération.
- [ ] Approfondir la narration et les interactions avec l'utilisateur.

---

## 09 — Bilan du workshop

Ce workshop nous a permis d'expérimenter une autre manière de générer des images, en associant nos propres créations graphiques à un programme informatique.

Nous avons également pu découvrir les possibilités et les limites de l'intelligence artificielle comme outil d'aide à la programmation.

Même si ChatGPT nous a aidés à construire une première base, il a été nécessaire de comprendre, de corriger et de modifier le code nous-mêmes pour arriver au résultat souhaité.

Notre projet reste perfectible, mais il nous a permis de créer un générateur dont nous pouvons comprendre le fonctionnement et que nous pouvons continuer à faire évoluer.

---

<div align="center">

### L'ÂME DES CRÉATURES

*Une créature, des choix, une part de hasard.*

Workshop IA — Master Création Numérique  
Université Rennes 2 — 2026-2027

</div>
