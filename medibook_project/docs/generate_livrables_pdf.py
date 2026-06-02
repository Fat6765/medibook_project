from pathlib import Path
import textwrap

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "MediBook_Livrables_1_3_4_5_7_8_9_10_graphique.pdf"

TITLE_FONT_PATH = "/opt/anaconda3/lib/python3.12/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans-Bold.ttf"
BODY_FONT_PATH = "/opt/anaconda3/lib/python3.12/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf"
MONO_FONT_PATH = "/opt/anaconda3/lib/python3.12/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSansMono.ttf"

PAGE_W = 1240
PAGE_H = 1754
MARGIN = 86


def load_font(path, size):
    return ImageFont.truetype(path, size=size)


TITLE_FONT = load_font(TITLE_FONT_PATH, 40)
SUBTITLE_FONT = load_font(BODY_FONT_PATH, 18)
SECTION_FONT = load_font(TITLE_FONT_PATH, 26)
BODY_FONT = load_font(BODY_FONT_PATH, 18)
BODY_SMALL = load_font(BODY_FONT_PATH, 15)
MONO_FONT = load_font(MONO_FONT_PATH, 13)
MONO_SMALL = load_font(MONO_FONT_PATH, 11)


def new_page():
    return Image.new("RGB", (PAGE_W, PAGE_H), "white")


def draw_header(draw, title, page_no):
    draw.rounded_rectangle((40, 32, PAGE_W - 40, 118), radius=26, fill=(17, 33, 44))
    draw.text((MARGIN, 52), title, font=TITLE_FONT, fill="white")
    draw.text((PAGE_W - 140, 55), f"{page_no:02d}", font=SECTION_FONT, fill=(138, 199, 203))


def draw_footer(draw):
    draw.line((MARGIN, PAGE_H - 82, PAGE_W - MARGIN, PAGE_H - 82), fill=(220, 228, 232), width=2)
    draw.text((MARGIN, PAGE_H - 64), "MediBook - livrables demandes par le PDF de consignes", font=BODY_SMALL, fill=(90, 115, 131))


def wrap_text(draw, text, font, width):
    lines = []
    for paragraph in text.split("\n"):
        if not paragraph:
            lines.append("")
            continue
        words = paragraph.split()
        current = ""
        for word in words:
            candidate = word if not current else f"{current} {word}"
            if draw.textbbox((0, 0), candidate, font=font)[2] <= width:
                current = candidate
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def draw_wrapped(draw, text, x, y, font=BODY_FONT, fill=(25, 40, 50), width=1050, line_gap=8):
    for line in wrap_text(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += draw.textbbox((0, 0), line or "A", font=font)[3] + line_gap
    return y


def draw_bullets(draw, bullets, x, y, font=BODY_FONT, width=1030, indent=28, bullet_gap=12):
    for bullet in bullets:
        wrapped = wrap_text(draw, bullet, font, width - indent)
        if not wrapped:
            continue
        draw.text((x, y), "•", font=font, fill=(20, 38, 50))
        draw.text((x + indent, y), wrapped[0], font=font, fill=(20, 38, 50))
        y += draw.textbbox((0, 0), wrapped[0] or "A", font=font)[3] + 6
        for cont in wrapped[1:]:
            draw.text((x + indent, y), cont, font=font, fill=(20, 38, 50))
            y += draw.textbbox((0, 0), cont or "A", font=font)[3] + 6
        y += bullet_gap
    return y


def draw_section_title(draw, title, x, y):
    draw.text((x, y), title, font=SECTION_FONT, fill=(15, 34, 48))
    y += draw.textbbox((0, 0), title, font=SECTION_FONT)[3] + 12
    draw.line((x, y, PAGE_W - MARGIN, y), fill=(19, 138, 143), width=3)
    return y + 18


def draw_code_block(draw, title, code, x, y, width=1050):
    y = draw_section_title(draw, title, x, y)
    pad = 18
    lines = code.rstrip().splitlines()
    wrapped_lines = []
    for raw in lines:
        if not raw.strip():
            wrapped_lines.append("")
            continue
        # preserve indentation as much as possible while wrapping long lines
        prefix = len(raw) - len(raw.lstrip(" "))
        base_indent = " " * prefix
        content = raw.lstrip(" ")
        current = base_indent
        for word in content.split(" "):
            candidate = word if current.strip() == "" else f"{current} {word}"
            if draw.textbbox((0, 0), candidate, font=MONO_SMALL)[2] <= width - pad * 2:
                current = candidate
            else:
                wrapped_lines.append(current)
                current = base_indent + word
        wrapped_lines.append(current)
    line_h = draw.textbbox((0, 0), "Ag", font=MONO_SMALL)[3] + 6
    box_h = line_h * max(len(wrapped_lines), 1) + pad * 2
    draw.rounded_rectangle((x, y, PAGE_W - MARGIN, y + box_h), radius=18, fill=(242, 248, 249), outline=(193, 215, 218), width=2)
    ty = y + pad
    for line in wrapped_lines:
        draw.text((x + pad, ty), line, font=MONO_SMALL, fill=(24, 35, 47))
        ty += line_h
    return y + box_h + 24


def draw_rounded_label(draw, box, title, body_lines, fill=(244, 248, 249), outline=(195, 219, 223)):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=18, fill=fill, outline=outline, width=2)
    draw.text((x1 + 16, y1 + 14), title, font=BODY_FONT, fill=(15, 34, 48))
    y = y1 + 48
    for line in body_lines:
        draw.text((x1 + 16, y), line, font=BODY_SMALL, fill=(30, 42, 55))
        y += draw.textbbox((0, 0), line or "A", font=BODY_SMALL)[3] + 6


def draw_actor(draw, center_x, top_y, name, width=150):
    head_r = 16
    body_top = top_y + 36
    body_bottom = body_top + 58
    arm_y = body_top + 16
    leg_y = body_bottom
    draw.ellipse((center_x - head_r, top_y, center_x + head_r, top_y + 2 * head_r), outline=(17, 33, 44), width=3)
    draw.line((center_x, top_y + 2 * head_r, center_x, body_bottom), fill=(17, 33, 44), width=3)
    draw.line((center_x - 24, arm_y, center_x + 24, arm_y), fill=(17, 33, 44), width=3)
    draw.line((center_x, body_bottom, center_x - 20, leg_y + 32), fill=(17, 33, 44), width=3)
    draw.line((center_x, body_bottom, center_x + 20, leg_y + 32), fill=(17, 33, 44), width=3)
    tw = draw.textbbox((0, 0), name, font=BODY_SMALL)[2]
    draw.text((center_x - tw / 2, leg_y + 38), name, font=BODY_SMALL, fill=(15, 34, 48))


def draw_usecase_oval(draw, box, text, fill=(255, 255, 255), outline=(19, 138, 143)):
    draw.ellipse(box, fill=fill, outline=outline, width=3)
    x1, y1, x2, y2 = box
    lines = wrap_text(draw, text, BODY_SMALL, int(x2 - x1 - 24))
    total_h = sum(draw.textbbox((0, 0), line or "A", font=BODY_SMALL)[3] + 2 for line in lines)
    y = y1 + ((y2 - y1) - total_h) / 2
    for line in lines:
        tw = draw.textbbox((0, 0), line, font=BODY_SMALL)[2]
        draw.text((x1 + ((x2 - x1) - tw) / 2, y), line, font=BODY_SMALL, fill=(15, 34, 48))
        y += draw.textbbox((0, 0), line or "A", font=BODY_SMALL)[3] + 2


def draw_connect(draw, x1, y1, x2, y2):
    draw.line((x1, y1, x2, y2), fill=(70, 102, 120), width=3)
    # arrow head
    dx = x2 - x1
    dy = y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux = dx / length
    uy = dy / length
    arrow = 12
    px = -uy
    py = ux
    p1 = (x2, y2)
    p2 = (x2 - ux * arrow - px * 6, y2 - uy * arrow - py * 6)
    p3 = (x2 - ux * arrow + px * 6, y2 - uy * arrow + py * 6)
    draw.polygon([p1, p2, p3], fill=(70, 102, 120))


def draw_class_box(draw, box, title, attrs=None, fill=(255, 255, 255), outline=(19, 138, 143)):
    attrs = attrs or []
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=12, fill=fill, outline=outline, width=3)
    title_h = 44
    draw.rectangle((x1, y1, x2, y1 + title_h), fill=(229, 244, 245), outline=outline)
    tw = draw.textbbox((0, 0), title, font=BODY_FONT)[2]
    draw.text((x1 + (x2 - x1 - tw) / 2, y1 + 10), title, font=BODY_FONT, fill=(15, 34, 48))
    draw.line((x1, y1 + title_h, x2, y1 + title_h), fill=outline, width=2)
    y = y1 + title_h + 10
    for attr in attrs:
        lines = wrap_text(draw, attr, BODY_SMALL, int((x2 - x1) - 20))
        for line in lines:
            draw.text((x1 + 10, y), line, font=BODY_SMALL, fill=(30, 42, 55))
            y += draw.textbbox((0, 0), line or "A", font=BODY_SMALL)[3] + 4
        y += 2


def page_cover():
    img = new_page()
    draw = ImageDraw.Draw(img)
    draw_header(draw, "MediBook - Livrables attendus", 1)
    y = 200
    draw.text((MARGIN, y), "Dossier de synthese pour les livrables 1, 3, 4, 5, 7, 8, 9 et 10", font=TITLE_FONT, fill=(15, 34, 48))
    y += 72
    y = draw_wrapped(
        draw,
        "Ce document regroupe les elements demandes par le cahier des charges du projet : code source, diagramme de cas d'utilisation, diagramme de classes, modele de donnees, description de la fonction IA, Dockerfile, docker-compose et pipeline GitHub Actions.",
        MARGIN,
        y,
        font=BODY_FONT,
        width=PAGE_W - 2 * MARGIN,
        line_gap=10,
    )
    y += 18
    draw.rounded_rectangle((MARGIN, y, PAGE_W - MARGIN, y + 280), radius=24, fill=(240, 248, 249), outline=(190, 220, 223), width=2)
    draw.text((MARGIN + 26, y + 24), "Livrables inclus", font=SECTION_FONT, fill=(15, 34, 48))
    y2 = y + 82
    y2 = draw_bullets(
        draw,
        [
            "1. Code source complet du projet.",
            "3. Diagramme de cas d'utilisation.",
            "4. Diagramme de classes.",
            "5. Modele de donnees.",
            "7. Description de la fonctionnalite IA.",
            "8. Dockerfile.",
            "9. docker-compose.yml.",
            "10. Pipeline GitHub Actions.",
        ],
        MARGIN + 26,
        y2,
        font=BODY_FONT,
        width=PAGE_W - 2 * MARGIN - 60,
        bullet_gap=8,
    )
    draw.text((MARGIN + 26, y + 222), "Document genere a partir de l'etat actuel du depot MediBook.", font=BODY_SMALL, fill=(90, 115, 131))
    draw_footer(draw)
    return img


def page_code_source():
    img = new_page()
    draw = ImageDraw.Draw(img)
    draw_header(draw, "1. Code source", 2)
    y = 150
    y = draw_section_title(draw, "Ce que contient le code source", MARGIN, y)
    y = draw_wrapped(
        draw,
        "Le code source du projet est organise autour de l'application Django 'medibook/' et des apps metier patients, doctors, schedules, appointments, notifications, dashboard et ai_orientation. La racine contient aussi Dockerfile, docker-compose.yml, requirements.txt et le workflow GitHub Actions.",
        MARGIN,
        y,
        font=BODY_FONT,
        width=PAGE_W - 2 * MARGIN,
        line_gap=10,
    )
    y += 18
    y = draw_section_title(draw, "Arborescence resume", MARGIN, y)
    tree = """medibook/
  accounts/
  patients/
  doctors/
  schedules/
  appointments/
  notifications/
  dashboard/
  ai_orientation/
  templates/
  static/
Dockerfile
docker-compose.yml
.github/workflows/ci-cd.yml
requirements.txt"""
    y = draw_code_block(draw, "Structure principale", tree, MARGIN, y, width=PAGE_W - 2 * MARGIN)
    draw_footer(draw)
    return img


def page_use_case():
    img = new_page()
    draw = ImageDraw.Draw(img)
    draw_header(draw, "3. Diagramme de cas d'utilisation", 3)
    y = 150
    y = draw_section_title(draw, "Acteurs et cas d'utilisation", MARGIN, y)
    y = draw_wrapped(
        draw,
        "Le projet cible quatre acteurs principaux: Visiteur, Patient, Medecin et Administrateur. Le Visiteur consulte les medecins, les specialites et l'orientation IA. Le Patient gere ses rendez-vous. L'Administrateur pilote les donnees et le suivi global. Le Medecin consulte ses disponibilites et son planning.",
        MARGIN,
        y,
        font=BODY_FONT,
        width=PAGE_W - 2 * MARGIN,
        line_gap=10,
    )
    y += 18
    system_box = (360, 450, 880, 960)
    draw.rounded_rectangle(system_box, radius=28, fill=(247, 252, 252), outline=(19, 138, 143), width=4)
    draw.text((system_box[0] + 24, system_box[1] + 18), "Plateforme MediBook", font=SECTION_FONT, fill=(15, 34, 48))
    draw.text((system_box[0] + 24, system_box[1] + 54), "Systeme de gestion medicale", font=BODY_SMALL, fill=(90, 115, 131))

    # actors
    draw_actor(draw, 170, 490, "Visiteur")
    draw_actor(draw, 170, 710, "Patient")
    draw_actor(draw, 1040, 500, "Medecin")
    draw_actor(draw, 1040, 720, "Administrateur")

    # use cases inside the system
    ovals = [
        ((430, 520, 590, 590), "Consulter medecins"),
        ((650, 520, 810, 590), "Consulter specialites"),
        ((430, 640, 590, 710), "Tester orientation IA"),
        ((650, 640, 810, 710), "Reserver un rendez-vous"),
        ((430, 760, 590, 830), "Modifier / annuler RDV"),
        ((650, 760, 810, 830), "Suivre disponibilites"),
        ((430, 880, 590, 950), "Gerer donnees"),
        ((650, 880, 810, 950), "Voir dashboard"),
    ]
    for box, label in ovals:
        draw_usecase_oval(draw, box, label)

    # connectors
    draw_connect(draw, 220, 560, 430, 555)
    draw_connect(draw, 220, 780, 430, 795)
    draw_connect(draw, 1060, 560, 810, 555)
    draw_connect(draw, 1060, 760, 810, 915)

    legend_y = 1020
    draw_rounded_label(
        draw,
        (MARGIN, legend_y, PAGE_W - MARGIN, legend_y + 230),
        "Lecture du diagramme",
        [
            "Visiteur: exploration des specialites et orientation IA.",
            "Patient: reservation, modification, annulation et suivi.",
            "Medecin: consultation des disponibilites et du planning.",
            "Administrateur: pilotage global des donnees et du tableau de bord.",
        ],
    )
    draw_footer(draw)
    return img


def page_class_and_model():
    img = new_page()
    draw = ImageDraw.Draw(img)
    draw_header(draw, "4. Diagramme de classes et 5. Modele de donnees", 4)
    y = 150
    y = draw_section_title(draw, "Diagramme de classes", MARGIN, y)
    # entities
    patient_box = (80, 360, 320, 540)
    medecin_box = (460, 330, 700, 560)
    spec_box = (860, 360, 1120, 520)
    rdv_box = (250, 760, 540, 980)
    dispo_box = (650, 760, 930, 950)
    notif_box = (960, 760, 1170, 930)
    analyse_box = (430, 1060, 770, 1250)

    draw_class_box(draw, patient_box, "ProfilPatient", ["nom", "prenom", "email", "telephone", "date_de_naissance"])
    draw_class_box(draw, medecin_box, "Medecin", ["nom", "prenom", "email", "telephone_professionnel", "specialite", "statut_actif"])
    draw_class_box(draw, spec_box, "Specialite", ["name", "description"])
    draw_class_box(draw, rdv_box, "RendezVous", ["patient", "medecin", "specialite", "date", "heure", "motif", "statut"])
    draw_class_box(draw, dispo_box, "Disponibilite", ["medecin", "date", "heure_debut", "heure_fin", "est_reserve"])
    draw_class_box(draw, notif_box, "Notification", ["rendez_vous", "type_notification", "message", "envoye_le"])
    draw_class_box(draw, analyse_box, "AnalyseSymptome", ["patient", "texte_symptomes", "specialite_recommandee", "score_confiance"])

    # relations
    draw_connect(draw, 320, 440, 460, 430)  # patient -> medecin (through rdv relation vicinity)
    draw_connect(draw, 580, 560, 430, 760)
    draw_connect(draw, 540, 760, 650, 760)
    draw_connect(draw, 700, 460, 860, 440)
    draw_connect(draw, 380, 500, 290, 760)
    draw_connect(draw, 670, 560, 1040, 760)
    draw_connect(draw, 670, 500, 770, 1060)
    draw_connect(draw, 320, 430, 430, 1060)

    draw_rounded_label(
        draw,
        (MARGIN, 1320, PAGE_W - MARGIN, 1525),
        "Relations a retenir",
        [
            "Specialite 1 ---- * Medecin",
            "Medecin 1 ---- * Disponibilite",
            "ProfilPatient 1 ---- * RendezVous",
            "Medecin 1 ---- * RendezVous",
            "RendezVous 1 ---- * Notification",
            "ProfilPatient 1 ---- * AnalyseSymptome",
            "Specialite 1 ---- * AnalyseSymptome",
        ],
    )
    y = 1560
    model_txt = (
        "ProfilPatient: nom, prenom, email unique, telephone, date_de_naissance.\n"
        "Specialite: name unique, description.\n"
        "Medecin: nom, prenom, email unique, telephone_professionnel, specialite, adresse_cabinet, statut_actif, created_at, photo.\n"
        "Disponibilite: medecin, date, heure_debut, heure_fin, est_reserve, avec contrainte d'unicite sur (medecin, date, heure_debut).\n"
        "RendezVous: patient, medecin, specialite, date, heure, motif, statut, date_creation, avec verification du creneau disponible.\n"
        "Notification: rendez_vous, type_notification, message, envoye_le, statut_succes.\n"
        "AnalyseSymptome: patient, texte_symptomes, specialite_recommandee, score_confiance, cree_le."
    )
    y = draw_wrapped(draw, model_txt, MARGIN, y, font=BODY_FONT, width=PAGE_W - 2 * MARGIN, line_gap=10)
    y += 8
    draw.rounded_rectangle((MARGIN, y, PAGE_W - MARGIN, y + 330), radius=20, fill=(243, 248, 249), outline=(195, 219, 223), width=2)
    draw.text((MARGIN + 18, y + 16), "Points metier importants", font=SECTION_FONT, fill=(15, 34, 48))
    bullets = [
        "Une specialite est rattachee a plusieurs medecins.",
        "Un medecin ne peut pas avoir deux rendez-vous au meme creneau.",
        "Un rendez-vous doit correspondre a une disponibilite existante.",
        "Les notifications permettent de tracer les actions importantes.",
        "Les analyses IA enregistrent l'orientation suggeree et le score de confiance.",
    ]
    draw_bullets(draw, bullets, MARGIN + 18, y + 72, font=BODY_FONT, width=PAGE_W - 2 * MARGIN - 36)
    draw_footer(draw)
    return img


def page_ai_and_docker():
    img = new_page()
    draw = ImageDraw.Draw(img)
    draw_header(draw, "7. IA, 8. Dockerfile, 9. docker-compose, 10. GitHub Actions", 5)
    y = 150
    y = draw_section_title(draw, "Fonctionnalite IA", MARGIN, y)
    ai_text = (
        "Le module ai_orientation applique une logique simple basee sur des mots-cles. "
        "Il compare le texte saisi par le patient avec une liste de symptomes par specialite "
        "(cardiologie, dermatologie, pediatrie, neurologie, ophtalmologie, pneumologie). "
        "La specialite la mieux alignee est recommandee, puis les medecins actifs correspondant "
        "a cette specialite sont affiches. Le systeme enregistre aussi l'analyse dans l'historique."
    )
    y = draw_wrapped(draw, ai_text, MARGIN, y, font=BODY_FONT, width=PAGE_W - 2 * MARGIN, line_gap=10)
    y += 12

    dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")
    compose = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/ci-cd.yml").read_text(encoding="utf-8")

    y = draw_code_block(draw, "8. Dockerfile", dockerfile, MARGIN, y, width=PAGE_W - 2 * MARGIN)
    if y > PAGE_H - 620:
        draw_footer(draw)
        return img
    y = draw_code_block(draw, "9. docker-compose.yml", compose, MARGIN, y, width=PAGE_W - 2 * MARGIN)
    if y > PAGE_H - 450:
        draw_footer(draw)
        return img
    draw_code_block(draw, "10. Workflow GitHub Actions", workflow, MARGIN, y, width=PAGE_W - 2 * MARGIN)
    draw_footer(draw)
    return img


def main():
    pages = [page_cover(), page_code_source(), page_use_case(), page_class_and_model(), page_ai_and_docker()]
    pages[0].save(OUT, save_all=True, append_images=pages[1:], format="PDF", resolution=150.0)
    print(f"Created {OUT}")


if __name__ == "__main__":
    main()
